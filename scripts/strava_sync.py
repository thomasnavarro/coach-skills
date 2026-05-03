#!/usr/bin/env python3
"""Pull recent activities from Strava and update ATHLETE.md.

Strava is secondary source — use garmin_sync.py --enrich-strava as primary workflow.
This script can be used standalone when Garmin is unavailable.

Usage:
  python scripts/strava_sync.py
  python scripts/strava_sync.py --days 28
"""

from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

os.environ["SILENCE_TOKEN_WARNINGS"] = "true"

sys.path.insert(0, str(Path(__file__).parent))

import yaml
from stravalib.client import Client

from compute_load import (
    compute_acwr,
    compute_acwr_ewma,
    compute_equivalent_distance,
    compute_intensity_distribution,
    compute_srpe,
    compute_weekly_volume,
    compute_zones,
    estimate_rpe,
    interpret_acwr,
)

TOKENS_PATH = Path(__file__).parent / ".strava-tokens.json"
ATHLETE_PATH = Path(__file__).parent.parent / "ATHLETE.md"
COACH_CONTEXT_PATH = Path(__file__).parent.parent / "coach-context.yaml"
DEFAULT_DAYS = 28

ACTIVITY_TYPES_KEEP = {
    "Run", "TrailRun", "Walk", "Hike", "VirtualRun",
    "Ride", "MountainBikeRide", "VirtualRide",
}

TYPE_MAP = {
    "Run": "Run",
    "TrailRun": "TrailRun",
    "Walk": "Walk",
    "Hike": "Hike",
    "VirtualRun": "Run",
    "Ride": "Ride",
    "MountainBikeRide": "MountainBike",
    "VirtualRide": "Ride",
}

SPORT_BY_TYPE = {
    "Run": "running",
    "TrailRun": "trail",
    "Walk": "running",
    "Hike": "trail",
    "Ride": "velo_route",
    "MountainBike": "vtt",
}


def load_tokens() -> dict:
    if not TOKENS_PATH.exists():
        print("Error: No tokens found. Run strava-auth.py first.")
        sys.exit(1)
    return json.loads(TOKENS_PATH.read_text())


def save_tokens(tokens: dict) -> None:
    TOKENS_PATH.write_text(json.dumps(tokens, indent=2))


def get_client(tokens: dict) -> Client:
    client = Client()
    now = datetime.now(timezone.utc).timestamp()
    if tokens["expires_at"] < now:
        print("  Refreshing expired token...")
        refreshed = client.refresh_access_token(
            client_id=tokens["client_id"],
            client_secret=tokens["client_secret"],
            refresh_token=tokens["refresh_token"],
        )
        tokens["access_token"] = refreshed["access_token"]
        tokens["refresh_token"] = refreshed["refresh_token"]
        tokens["expires_at"] = refreshed["expires_at"]
        save_tokens(tokens)
    client.access_token = tokens["access_token"]
    return client


def fetch_activities(client: Client, days: int) -> list[dict]:
    """Fetch activities from last N days, return as plain dicts."""
    after = datetime.now(timezone.utc) - timedelta(days=days)
    raw = client.get_activities(after=after)

    activities = []
    for a in raw:
        atype_raw = a.type.root if a.type else "Run"
        if atype_raw not in ACTIVITY_TYPES_KEEP:
            continue

        mapped_type = TYPE_MAP.get(atype_raw, "Run")

        distance_km = round(float(a.distance) / 1000, 2) if a.distance else 0
        duration_min = round(float(a.moving_time) / 60, 1) if a.moving_time else 0
        elevation_m = round(float(a.total_elevation_gain)) if a.total_elevation_gain else 0
        avg_hr = float(a.average_heartrate) if a.average_heartrate else None
        max_hr = int(a.max_heartrate) if a.max_heartrate else None

        # Cadence: Strava reports in steps/min for runs (already doubled in their API)
        avg_cadence = None
        if a.average_cadence is not None:
            raw_cad = float(a.average_cadence)
            # Strava returns one-foot cadence (steps/min per foot) for runs → ×2
            if mapped_type in ("Run", "TrailRun", "Walk", "Hike"):
                avg_cadence = int(round(raw_cad * 2))
            else:
                avg_cadence = int(round(raw_cad))

        # Effort / load
        suffer_score = _int_or_none(getattr(a, "suffer_score", None))
        pr_count = _int_or_none(getattr(a, "pr_count", None))
        achievement_count = _int_or_none(getattr(a, "achievement_count", None))

        # Power (running power or cycling watts)
        avg_watts = _float_or_none(getattr(a, "average_watts", None))
        weighted_avg_watts = _float_or_none(getattr(a, "weighted_average_watts", None))
        kilojoules = _float_or_none(getattr(a, "kilojoules", None))

        # Speed
        avg_speed_ms = float(a.average_speed) if a.average_speed else None
        max_speed_ms = float(a.max_speed) if a.max_speed else None

        date = a.start_date_local or a.start_date
        if date and date.tzinfo:
            date = date.replace(tzinfo=None)

        avg_pace = round(duration_min / distance_km, 2) if distance_km > 0 else None

        activities.append({
            "date": date,
            "type": mapped_type,
            "name": a.name,
            "distance_km": distance_km,
            "duration_min": duration_min,
            "elevation_m": elevation_m,
            "avg_hr": avg_hr,
            "max_hr": max_hr,
            "avg_pace_min_km": avg_pace,
            "avg_cadence_spm": avg_cadence,
            "suffer_score": suffer_score,
            "pr_count": pr_count,
            "achievement_count": achievement_count,
            "avg_watts": avg_watts,
            "weighted_avg_watts": weighted_avg_watts,
            "kilojoules": kilojoules,
            "avg_speed_ms": avg_speed_ms,
            "max_speed_ms": max_speed_ms,
            "source": "strava",
            "_strava_id": getattr(a, "id", None),
        })

    activities.sort(key=lambda x: x["date"])
    return activities


def fetch_athlete_stats(client: Client) -> dict | None:
    """Fetch overall athlete stats from Strava."""
    try:
        athlete = client.get_athlete()
        stats = client.get_athlete_stats(athlete.id)
        if not stats:
            return None
        return {
            "ytd_run_km": round(float(stats.ytd_run_totals.distance) / 1000, 1) if stats.ytd_run_totals else None,
            "ytd_run_elevation_m": int(stats.ytd_run_totals.elevation_gain) if stats.ytd_run_totals else None,
            "ytd_run_count": stats.ytd_run_totals.count if stats.ytd_run_totals else None,
            "all_time_run_km": round(float(stats.all_run_totals.distance) / 1000, 1) if stats.all_run_totals else None,
            "recent_run_km": round(float(stats.recent_run_totals.distance) / 1000, 1) if stats.recent_run_totals else None,
        }
    except Exception:
        return None


def enrich_with_load(
    activities: list[dict], resting_hr: float, max_hr: float
) -> list[dict]:
    for a in activities:
        if a["avg_hr"] and max_hr > resting_hr:
            rpe = estimate_rpe(a["avg_hr"], resting_hr, max_hr)
        else:
            rpe = 4.0 if a["duration_min"] < 60 else 6.0
        a["rpe"] = rpe
        a["srpe"] = compute_srpe(a["duration_min"], rpe)
    return activities


def read_athlete_md() -> tuple[dict, str]:
    if not ATHLETE_PATH.exists():
        return {}, "\n# Notes\n\n## Profil\n\n## Blessures\n- Aucune\n\n## Contraintes\n\n"
    content = ATHLETE_PATH.read_text()
    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            return yaml.safe_load(parts[1]) or {}, parts[2]
    return {}, content


def write_athlete_md(yaml_data: dict, md_body: str) -> None:
    yaml_str = yaml.dump(
        yaml_data, default_flow_style=False, allow_unicode=True, sort_keys=False
    )
    ATHLETE_PATH.write_text(f"---\n{yaml_str}---\n{md_body}")


def build_activities_yaml(activities: list[dict]) -> list[dict]:
    result = []
    for a in activities:
        entry: dict = {
            "date": a["date"].strftime("%Y-%m-%d"),
            "type": a["type"],
            "name": a.get("name", ""),
            "distance_km": a["distance_km"],
            "duration_min": a["duration_min"],
            "elevation_m": a["elevation_m"],
            "avg_hr": a["avg_hr"],
            "max_hr": a["max_hr"],
            "avg_pace_min_km": a["avg_pace_min_km"],
            "srpe": a.get("srpe"),
        }
        for field in (
            "avg_cadence_spm", "suffer_score", "pr_count",
            "avg_watts", "weighted_avg_watts", "kilojoules",
        ):
            val = a.get(field)
            if val is not None:
                entry[field] = val
        entry["source"] = a.get("source", "strava")
        result.append(entry)
    return result


def write_coach_context(yaml_data: dict, activities: list[dict]) -> None:  # craftsman-ignore: PY002
    """Génère coach-context.yaml depuis les données Strava seules (fallback sans Garmin)."""
    load = yaml_data.get("load", {})
    race = yaml_data.get("race", {})
    zones = yaml_data.get("zones", {})

    last = activities[-1] if activities else {}
    last_act: dict = {}
    if last:
        last_act = {
            "date": last["date"].strftime("%Y-%m-%d"),
            "type": last.get("type"),
            "name": last.get("name"),
            "distance_km": last.get("distance_km"),
            "elevation_m": last.get("elevation_m"),
            "duration_min": last.get("duration_min"),
            "avg_hr": last.get("avg_hr"),
            "srpe": last.get("srpe"),
        }

    ctx = {
        "generated": datetime.now().strftime("%Y-%m-%d"),
        "source": "strava",
        "sport": yaml_data.get("sport", "trail"),
        "athlete": {
            "name": yaml_data.get("name"),
            "age": yaml_data.get("age"),
            "weight_kg": yaml_data.get("weight_kg"),
            "resting_hr": yaml_data.get("resting_hr"),
            "max_hr": yaml_data.get("max_hr"),
        },
        "zones": {k: v for k, v in zones.items() if k.startswith("z")},
        "zones_method": zones.get("method"),
        "load": {
            "acwr_ewma": load.get("acwr_ewma"),
            "acwr_rolling": load.get("acwr"),
            "weekly_km": load.get("weekly_volume_km"),
            "weekly_de_km": load.get("weekly_de_km"),
            "weekly_elevation_m": load.get("weekly_elevation_m"),
            "intensity_7d": load.get("intensity_distribution_7d"),
        },
        "last_activity": last_act or None,
        "strava_stats": yaml_data.get("strava_stats"),
        "race": {
            "name": race.get("name") if isinstance(race, dict) else yaml_data.get("race"),
            "date": str(yaml_data.get("race", {}).get("date", "")) if isinstance(yaml_data.get("race"), dict) else None,
            "distance_km": race.get("distance_km") if isinstance(race, dict) else None,
            "elevation_m": race.get("elevation_gain_m") if isinstance(race, dict) else None,
            "objective": race.get("objective") if isinstance(race, dict) else None,
        } if race else None,
    }

    COACH_CONTEXT_PATH.write_text(
        yaml.dump(ctx, default_flow_style=False, allow_unicode=True, sort_keys=False)
    )


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _float_or_none(v) -> float | None:
    try:
        return round(float(v), 1) if v is not None else None
    except (TypeError, ValueError):
        return None


def _int_or_none(v) -> int | None:
    try:
        return int(v) if v is not None else None
    except (TypeError, ValueError):
        return None


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:  # craftsman-ignore: PY002
    import argparse

    parser = argparse.ArgumentParser(description="Sync Strava → ATHLETE.md")
    parser.add_argument("--days", type=int, default=DEFAULT_DAYS)
    args = parser.parse_args()

    print(f"=== Strava Sync ({args.days} days) ===\n")

    tokens = load_tokens()
    client = get_client(tokens)

    print(f"  Fetching activities (last {args.days} days)...")
    activities = fetch_activities(client, args.days)
    print(f"  Found {len(activities)} activities.\n")

    if not activities:
        print("  No activities found. ATHLETE.md not updated.")
        return

    yaml_data, md_body = read_athlete_md()
    resting_hr = yaml_data.get("resting_hr", 50)
    max_hr_val = yaml_data.get("max_hr", 190)
    athlete_sport = yaml_data.get("sport", "trail")

    observed_max = max((a["max_hr"] for a in activities if a["max_hr"]), default=None)
    if observed_max and observed_max > max_hr_val:
        print(f"  ⚠ Observed max HR ({observed_max}) > configured ({max_hr_val})")
        print(f"    Updating max_hr to {observed_max}")
        max_hr_val = observed_max
        yaml_data["max_hr"] = observed_max

    for a in activities:
        a["sport"] = SPORT_BY_TYPE.get(a["type"], athlete_sport)

    activities = enrich_with_load(activities, resting_hr, max_hr_val)

    now = datetime.now()
    acwr = compute_acwr(activities, now)
    ewma = compute_acwr_ewma(activities, now)
    weekly = compute_weekly_volume(activities, now, sport=athlete_sport)
    distribution = compute_intensity_distribution(activities, now, days=7)
    cutoff_7 = now - timedelta(days=7)
    acute_load = sum(a["srpe"] for a in activities if a["date"] >= cutoff_7)
    chronic_load = sum(a["srpe"] for a in activities) / 4

    zones = compute_zones(resting_hr, max_hr_val)
    zones["source"] = "estimated"
    zones["updated"] = now.strftime("%Y-%m-%d")
    zones["method"] = (
        f"Karvonen (HRR = {max_hr_val} - {resting_hr} = {max_hr_val - resting_hr})"
    )
    yaml_data["zones"] = zones
    yaml_data["load"] = {
        "updated": now.strftime("%Y-%m-%d"),
        "acwr": acwr,
        "acwr_ewma": ewma["acwr"],
        "acute_load_7d": round(acute_load, 1),
        "chronic_load_28d": round(chronic_load, 1),
        "weekly_volume_km": weekly["km"],
        "weekly_de_km": weekly["de_km"],
        "weekly_elevation_m": weekly["elevation_m"],
        "intensity_distribution_7d": {
            "easy_pct": distribution["easy_pct"],
            "quality_pct": distribution["quality_pct"],
            "gray_pct": distribution["gray_pct"],
            "polarization_ok": distribution["polarization_ok"],
        },
    }
    yaml_data["recent_activities"] = build_activities_yaml(activities)

    print("  Fetching athlete stats (YTD, all-time)...")
    strava_stats = fetch_athlete_stats(client)
    if strava_stats:
        yaml_data["strava_stats"] = strava_stats
        print(f"  Stats: YTD run {strava_stats.get('ytd_run_km')} km")

    write_athlete_md(yaml_data, md_body)
    write_coach_context(yaml_data, activities)

    last = activities[-1]
    cad = last.get("avg_cadence_spm")
    print(f"\n  Activities synced  : {len(activities)}")
    print(f"  Weekly volume      : {weekly['km']} km (DE {weekly['de_km']} km) / {weekly['elevation_m']} m D+")
    print(f"  ACWR rolling       : {interpret_acwr(acwr)}")
    print(f"  ACWR EWMA          : {interpret_acwr(ewma['acwr'])}")
    polar_ok = "✓" if distribution["polarization_ok"] else "⚠"
    print(f"  80/20 distribution : {polar_ok} easy {distribution['easy_pct']}% · quality {distribution['quality_pct']}% · gray {distribution['gray_pct']}%")
    print(
        f"  Last activity      : {last['date'].strftime('%Y-%m-%d')} — "
        f"{last['distance_km']} km, avg HR {last['avg_hr'] or 'N/A'}"
        + (f", cadence {cad} spm" if cad else "")
    )

    if acwr and acwr > 1.3:
        print(f"\n  ⚠ ACWR {acwr} > 1.3 — considère réduire la charge")
    if acwr and acwr < 0.8:
        print(f"\n  ⚠ ACWR {acwr} < 0.8 — sous-stimulé")

    print(f"\n  ATHLETE.md updated at {ATHLETE_PATH}")
    print(f"  coach-context.yaml updated at {COACH_CONTEXT_PATH}")


if __name__ == "__main__":
    main()
