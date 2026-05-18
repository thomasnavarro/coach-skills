#!/usr/bin/env python3
"""Pull ultra-enriched race details: Garmin (GPX + splits + streams) + Strava (streams enrichment).

Output: data/races/<date>-<slug>/{race.gpx, garmin_*.json, strava_*.json, per_km.json, summary.md}

Usage:
  python scripts/race_details.py --date 2026-05-09 --slug besancon-trail
  python scripts/race_details.py --date 2026-05-09 --slug besancon-trail --sport trail
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

os.environ["SILENCE_TOKEN_WARNINGS"] = "true"

ROOT = Path(__file__).resolve().parent.parent
TOKENS_GARMIN = Path(__file__).parent / ".garmin-tokens"
TOKENS_STRAVA = Path(__file__).parent / ".strava-tokens.json"
ENV_PATH = ROOT / ".env"
CONTEXT_PATH = ROOT / "coach-context.yaml"


# ---------------------------------------------------------------------------
# Auth
# ---------------------------------------------------------------------------

def load_garmin():
    from garminconnect import Garmin
    from dotenv import load_dotenv

    load_dotenv(ENV_PATH)
    email = os.getenv("GARMIN_EMAIL")
    password = os.getenv("GARMIN_PASSWORD")
    if not email or not password:
        print("Error: No Garmin credentials in .env"); sys.exit(1)
    TOKENS_GARMIN.mkdir(parents=True, exist_ok=True)
    garmin = Garmin(email=email, password=password)
    garmin.login(str(TOKENS_GARMIN))
    return garmin


def load_strava():
    from stravalib.client import Client
    if not TOKENS_STRAVA.exists():
        print("Warn: No Strava tokens — skipping Strava enrichment"); return None
    tok = json.loads(TOKENS_STRAVA.read_text())
    client = Client()
    if tok["expires_at"] < datetime.now(timezone.utc).timestamp():
        refreshed = client.refresh_access_token(
            client_id=tok["client_id"],
            client_secret=tok["client_secret"],
            refresh_token=tok["refresh_token"],
        )
        tok.update({
            "access_token": refreshed["access_token"],
            "refresh_token": refreshed["refresh_token"],
            "expires_at": refreshed["expires_at"],
        })
        TOKENS_STRAVA.write_text(json.dumps(tok, indent=2))
    client.access_token = tok["access_token"]
    return client


# ---------------------------------------------------------------------------
# Activity lookup
# ---------------------------------------------------------------------------

def find_garmin_activity(garmin, date_str: str, sport_filter: str | None = None):
    activities = garmin.get_activities_by_date(date_str, date_str)
    if sport_filter:
        activities = [a for a in activities
                      if sport_filter.lower() in (a.get("activityType", {}).get("typeKey") or "").lower()]
    if not activities:
        return None
    return max(activities, key=lambda act: act.get("distance", 0) or 0)


def find_strava_activity(client, date_str: str):
    after = datetime.strptime(date_str, "%Y-%m-%d").replace(tzinfo=timezone.utc) - timedelta(hours=2)
    before = after + timedelta(days=1, hours=4)
    activities = list(client.get_activities(after=after, before=before, limit=30))
    if not activities:
        return None
    return max(activities, key=lambda act: float(act.distance or 0))


# ---------------------------------------------------------------------------
# Zones helper
# ---------------------------------------------------------------------------

def load_zones() -> dict:
    _fallback = {"z1": [128, 142], "z2": [142, 156], "z3": [156, 170], "z4": [170, 181], "z5": [181, 198]}
    if not CONTEXT_PATH.exists():
        return _fallback
    ctx = yaml.safe_load(CONTEXT_PATH.read_text()) or {}
    return ctx.get("zones") or _fallback


def hr_to_zone(heart_rate: float, zones: dict) -> str:
    if heart_rate is None:
        return "?"
    z1_low = zones["z1"][0]
    if heart_rate < z1_low:
        return "z1"
    for zone in ("z1", "z2", "z3", "z4"):
        low_bpm, high_bpm = zones[zone]
        if low_bpm <= heart_rate < high_bpm:
            return zone
    return "z5"


# ---------------------------------------------------------------------------
# Per-km enrichment
# ---------------------------------------------------------------------------

def _segment_metrics(seg_hr, seg_alt, seg_grade, seg_cad, zones):
    zone_count = {"z1": 0, "z2": 0, "z3": 0, "z4": 0, "z5": 0}
    for heart_rate in seg_hr:
        zone_count[hr_to_zone(heart_rate, zones)] += 1
    pairs = list(zip(seg_alt, seg_alt[1:]))
    elev_gain = sum(max(0, b - a) for a, b in pairs)
    elev_loss = sum(max(0, a - b) for a, b in pairs)
    return {
        "zone_count": zone_count,
        "zone_dominant": max(zone_count, key=zone_count.get) if seg_hr else None,
        "elev_gain": elev_gain,
        "elev_loss": elev_loss,
        "hr_avg": round(sum(seg_hr) / len(seg_hr), 1) if seg_hr else None,
        "hr_max": max(seg_hr) if seg_hr else None,
        "hr_min": min(seg_hr) if seg_hr else None,
        "grade_avg": round(sum(seg_grade) / len(seg_grade), 1) if seg_grade else None,
        "cadence_avg": round(sum(seg_cad) / len(seg_cad), 0) if seg_cad else None,
    }


def _stream(streams: dict, key: str) -> list:
    return streams.get(key, {}).get("data", [])


def per_km_from_strava_streams(streams: dict, zones: dict) -> list[dict]:  # craftsman-ignore: PY002
    """Compute per-km enriched rows from Strava streams (1Hz)."""
    if not streams:
        return []
    time_data = _stream(streams, "time")
    dist_data = _stream(streams, "distance")
    hr_data = _stream(streams, "heartrate")
    alt_data = _stream(streams, "altitude")
    grade_data = _stream(streams, "grade_smooth")
    cad_data = _stream(streams, "cadence")

    if not dist_data or not time_data:
        return []

    rows = []
    target_km = 1
    seg_start = 0
    total_samples = len(dist_data)

    for index in range(total_samples):
        if dist_data[index] >= target_km * 1000 or index == total_samples - 1:
            seg_slice = slice(seg_start, index + 1)
            seg_hr = [x for x in hr_data[seg_slice] if x] if hr_data else []
            seg_alt = [x for x in alt_data[seg_slice] if x is not None] if alt_data else []
            seg_grade = [x for x in grade_data[seg_slice] if x is not None] if grade_data else []
            seg_cad = [x for x in cad_data[seg_slice] if x] if cad_data else []
            metrics = _segment_metrics(seg_hr, seg_alt, seg_grade, seg_cad, zones)

            duration_s = time_data[index] - time_data[seg_start]
            dist_seg_m = dist_data[index] - dist_data[seg_start]
            pace_s_per_km = duration_s * 1000 / dist_seg_m if dist_seg_m else 0
            zone_count = metrics["zone_count"]
            samples = max(1, len(seg_hr))

            rows.append({
                "km": target_km,
                "dist_m": round(dist_seg_m, 0),
                "duration_s": int(duration_s),
                "pace_min_km": f"{int(pace_s_per_km // 60)}:{int(pace_s_per_km % 60):02d}",
                "hr_avg": metrics["hr_avg"],
                "hr_max": metrics["hr_max"],
                "hr_min": metrics["hr_min"],
                "elev_gain_m": round(metrics["elev_gain"], 1),
                "elev_loss_m": round(metrics["elev_loss"], 1),
                "grade_avg_pct": metrics["grade_avg"],
                "cadence_avg_spm": metrics["cadence_avg"],
                "speed_avg_kmh": round(3.6 * dist_seg_m / duration_s, 2) if duration_s else None,
                "zone_dominant": metrics["zone_dominant"],
                "zone_distribution_pct": {z: round(100 * v / samples, 1) for z, v in zone_count.items()},
            })
            seg_start = index
            target_km += 1
            if dist_data[index] >= target_km * 1000:
                target_km = int(dist_data[index] // 1000) + 1

    return rows


# ---------------------------------------------------------------------------
# Markdown summary
# ---------------------------------------------------------------------------

def _f_to_c(f) -> float | None:
    return round((f - 32) * 5 / 9, 1) if isinstance(f, (int, float)) else None


def _md_overview(activity: dict, weather: dict | None, strava_summary: dict | None) -> list[str]:
    lines = ["## Vue d'ensemble\n"]
    dist_km = (activity.get("distance") or 0) / 1000
    dur_min = (activity.get("duration") or 0) / 60
    lines.append(f"- Distance: **{dist_km:.2f} km**")
    lines.append(f"- D+: **{(activity.get('elevationGain') or 0):.0f} m** · D-: {(activity.get('elevationLoss') or 0):.0f} m")
    lines.append(f"- Durée: **{dur_min:.1f} min** ({dur_min/60:.2f}h)")
    lines.append(f"- HR avg: {activity.get('averageHR')} · max: {activity.get('maxHR')}")
    lines.append(f"- Cadence avg: {activity.get('averageRunningCadenceInStepsPerMinute')} spm")
    if weather:
        temp_c = _f_to_c(weather.get("temp"))
        feel_c = _f_to_c(weather.get("apparentTemp"))
        lines.append(
            f"- Météo (départ): T° {temp_c}°C · ressenti {feel_c}°C · "
            f"humidité {weather.get('relativeHumidity')}% · vent {weather.get('windSpeed')} m/s"
        )
    if strava_summary and strava_summary.get("average_temp") is not None:
        lines.append(f"- T° moyenne course (Strava): {strava_summary.get('average_temp')}°C")
    if strava_summary:
        lines.append(f"- Suffer score Strava: {strava_summary.get('suffer_score')}")
    lines.append("")
    return lines


def _md_splits_table(rows: list[dict]) -> list[str]:
    lines = ["## Splits par KM (Strava streams 1Hz + zones HR Karvonen)\n"]
    lines.append("| KM | Pace | HR avg | HR max | D+ | D- | Pente% | Zone | Cadence |")
    lines.append("|---:|------|-------:|-------:|---:|---:|-------:|------|--------:|")
    for row in rows:
        lines.append(
            f"| {row['km']} | {row['pace_min_km']} | "
            f"{row['hr_avg'] or '-'} | {row['hr_max'] or '-'} | "
            f"{row['elev_gain_m']:.0f} | {row['elev_loss_m']:.0f} | "
            f"{row['grade_avg_pct'] if row['grade_avg_pct'] is not None else '-'} | "
            f"{row['zone_dominant'] or '-'} | "
            f"{row['cadence_avg_spm'] if row['cadence_avg_spm'] is not None else '-'} |"
        )
    lines.append("")
    return lines


def _md_quick_stats(rows: list[dict]) -> list[str]:
    lines = ["## Statistiques rapides\n"]
    hrs = [r["hr_avg"] for r in rows if r["hr_avg"]]
    if hrs:
        lines.append(f"- HR moy splits: {sum(hrs)/len(hrs):.1f}")
        max_hrs = [r["hr_max"] for r in rows if r["hr_max"]]
        if max_hrs:
            lines.append(f"- HR max global: {max(max_hrs)}")
    zone_total = {"z1": 0, "z2": 0, "z3": 0, "z4": 0, "z5": 0}
    for row in rows:
        for zone, pct in (row["zone_distribution_pct"] or {}).items():
            zone_total[zone] += pct
    n_rows = len(rows)
    if n_rows:
        lines.append(
            "- Distribution zones (moyenne km): "
            + " · ".join(f"{z.upper()}: {v/n_rows:.1f}%" for z, v in zone_total.items())
        )
    lines.append("")
    return lines


def build_summary_md(activity, weather, rows, strava_summary):
    name = activity.get("activityName", "Race")
    lines = [f"# Race details — {name}\n"]
    lines += _md_overview(activity, weather, strava_summary)
    if rows:
        lines += _md_splits_table(rows)
        lines += _md_quick_stats(rows)
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Fetch helpers
# ---------------------------------------------------------------------------

def _save_json(out_dir: Path, name: str, payload):
    (out_dir / name).write_text(json.dumps(payload, indent=2, default=str))


def fetch_garmin_full(garmin, activity_id, out_dir):
    weather = None
    fetchers = [
        ("GPX", lambda: garmin.download_activity(activity_id, dl_fmt=garmin.ActivityDownloadFormat.GPX),
         lambda payload: (out_dir / "race.gpx").write_bytes(payload)),
        ("Splits", lambda: garmin.get_activity_splits(activity_id),
         lambda payload: _save_json(out_dir, "garmin_splits.json", payload)),
        ("Details", lambda: garmin.get_activity_details(activity_id),
         lambda payload: _save_json(out_dir, "garmin_details.json", payload)),
        ("HR zones", lambda: garmin.get_activity_hr_in_timezones(activity_id),
         lambda payload: _save_json(out_dir, "garmin_hr_zones.json", payload)),
    ]
    for label, fetch_fn, save_fn in fetchers:
        try:
            payload = fetch_fn()
            save_fn(payload)
            print(f"  {label}: OK")
        except Exception as exc:
            print(f"  {label} FAIL: {exc}")
    try:
        weather = garmin.get_activity_weather(activity_id)
        _save_json(out_dir, "garmin_weather.json", weather)
        print(f"  Weather: T°{_f_to_c(weather.get('temp'))}°C")
    except Exception as exc:
        print(f"  Weather FAIL: {exc}")
    return weather


def fetch_strava_full(strava_client, date_str, out_dir):
    if not strava_client:
        return None, {}
    try:
        activity = find_strava_activity(strava_client, date_str)
        if not activity:
            print("  No Strava activity"); return None, {}
        activity_id = activity.id
        summary = {
            "id": activity_id, "name": activity.name,
            "distance": float(activity.distance or 0),
            "moving_time": int(activity.moving_time or 0),
            "elapsed_time": int(activity.elapsed_time or 0),
            "total_elevation_gain": float(activity.total_elevation_gain or 0),
            "average_heartrate": getattr(activity, "average_heartrate", None),
            "max_heartrate": getattr(activity, "max_heartrate", None),
            "suffer_score": getattr(activity, "suffer_score", None),
            "kudos_count": activity.kudos_count,
            "average_temp": getattr(activity, "average_temp", None),
        }
        _save_json(out_dir, "strava_summary.json", summary)
        print(f"  Strava activity: {activity_id} - {activity.name}")
        stream_keys = ["time", "distance", "heartrate", "altitude",
                       "velocity_smooth", "cadence", "latlng",
                       "grade_smooth", "temp", "moving"]
        raw_streams = strava_client.get_activity_streams(activity_id, types=stream_keys, resolution="high")
        streams = {k: {"data": v.data} for k, v in raw_streams.items()}
        _save_json(out_dir, "strava_streams.json", streams)
        first_key = next(iter(streams))
        print(f"  Streams: {list(streams.keys())} ({len(streams[first_key]['data'])} samples)")
        return summary, streams
    except Exception as exc:
        print(f"  Strava FAIL: {exc}"); return None, {}


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", required=True, help="YYYY-MM-DD")
    parser.add_argument("--slug", required=True, help="dirname slug (e.g. besancon-trail)")
    parser.add_argument("--sport", default=None, help="filter by Garmin typeKey (running, trail_running, ...)")
    args = parser.parse_args()

    out_dir = ROOT / "data" / "races" / f"{args.date}-{args.slug}"
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"=== Race details — {args.date} ===\n  Output: {out_dir}\n")

    zones = load_zones()
    print(f"  Zones HR loaded: {zones}\n")

    print("→ Garmin authentication…")
    garmin = load_garmin()
    print("  OK")

    print("→ Finding Garmin activity…")
    activity = find_garmin_activity(garmin, args.date, args.sport)
    if not activity:
        print("ERR: No Garmin activity for that date"); return 1
    activity_id = activity["activityId"]
    print(f"  Found: {activity.get('activityName')} (id {activity_id})")
    _save_json(out_dir, "garmin_summary.json", activity)

    print("\n→ Fetching Garmin full payload…")
    weather = fetch_garmin_full(garmin, activity_id, out_dir)

    print("\n→ Strava authentication & fetch…")
    strava_client = load_strava()
    strava_summary, streams = fetch_strava_full(strava_client, args.date, out_dir)

    print("\n→ Computing per-km enrichment…")
    rows = per_km_from_strava_streams(streams, zones)
    if rows:
        _save_json(out_dir, "per_km.json", rows)
        print(f"  Per-km rows: {len(rows)}")

    summary_md = build_summary_md(activity, weather, rows, strava_summary)
    (out_dir / "summary.md").write_text(summary_md)
    print(f"\n✓ Done → {out_dir}/summary.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
