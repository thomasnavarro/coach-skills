#!/usr/bin/env python3
"""Pull activities and wellness data from Garmin Connect → ATHLETE.md.

Garmin is the primary source. Use --enrich-strava to fill gaps via Strava.

Usage:
  python scripts/garmin_sync.py
  python scripts/garmin_sync.py --days 28
  python scripts/garmin_sync.py --enrich-strava
"""

from __future__ import annotations

import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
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

TOKENS_DIR = Path(__file__).parent / ".garmin-tokens"
ENV_PATH = Path(__file__).parent.parent / ".env"
ATHLETE_PATH = Path(__file__).parent.parent / "ATHLETE.md"
DEFAULT_DAYS = 28

ACTIVITY_TYPES_KEEP = {
    "running", "trail_running", "walking", "hiking",
    "treadmill_running", "indoor_running",
    "cycling", "road_biking", "mountain_biking",
    "indoor_cycling", "virtual_ride",
}

TYPE_MAP = {
    "running": "Run",
    "trail_running": "TrailRun",
    "walking": "Walk",
    "hiking": "Hike",
    "treadmill_running": "Run",
    "indoor_running": "Run",
    "cycling": "Ride",
    "road_biking": "Ride",
    "mountain_biking": "MountainBike",
    "indoor_cycling": "Ride",
    "virtual_ride": "Ride",
}

# Mapping type activité → sport (pour DE et modules coach)
SPORT_BY_TYPE = {
    "Run": "running",
    "TrailRun": "trail",
    "Walk": "running",
    "Hike": "trail",
    "Ride": "velo_route",
    "MountainBike": "vtt",
}


# ---------------------------------------------------------------------------
# Auth
# ---------------------------------------------------------------------------

def load_client():
    """Return an authenticated Garmin client. Exits on failure."""
    from garminconnect import Garmin
    from dotenv import load_dotenv
    import os

    load_dotenv(ENV_PATH)
    email = os.getenv("GARMIN_EMAIL")
    password = os.getenv("GARMIN_PASSWORD")

    if not email or not password:
        print("Error: No credentials in .env")
        print("Run garmin_auth.py first.")
        sys.exit(1)

    try:
        TOKENS_DIR.mkdir(parents=True, exist_ok=True)
        client = Garmin(email=email, password=password)
        # login(path) loads saved tokens if present, does full login + save otherwise
        client.login(str(TOKENS_DIR))
        return client
    except Exception as e:
        print(f"Error: Authentication failed — {e}")
        print("Run garmin_auth.py to re-authenticate.")
        sys.exit(1)


# ---------------------------------------------------------------------------
# Activities
# ---------------------------------------------------------------------------

def fetch_activities(client, days: int) -> list[dict]:  # craftsman-ignore: PY002
    """Fetch run/trail/walk activities from last N days."""
    end_dt = datetime.now()
    start_dt = end_dt - timedelta(days=days)
    start_str = start_dt.strftime("%Y-%m-%d")
    end_str = end_dt.strftime("%Y-%m-%d")

    raw = client.get_activities_by_date(start_str, end_str)

    activities = []
    for a in raw:
        atype = (a.get("activityType", {}).get("typeKey") or "").lower()
        if atype not in ACTIVITY_TYPES_KEEP:
            continue

        activity_id = a.get("activityId")

        distance_m = a.get("distance") or 0
        distance_km = round(distance_m / 1000, 2)
        duration_s = a.get("duration") or 0
        duration_min = round(duration_s / 60, 1)
        elevation_m = round(a.get("elevationGain") or 0)
        avg_hr = _float_or_none(a.get("averageHR"))
        max_hr = _int_or_none(a.get("maxHR"))

        # Cadence: Garmin reports steps/min directly in newer firmware
        avg_cadence = _int_or_none(a.get("averageRunningCadenceInStepsPerMinute"))
        max_cadence = _int_or_none(a.get("maxRunningCadenceInStepsPerMinute"))

        te_aerobic = _float_or_none(a.get("aerobicTrainingEffect"))
        te_anaerobic = _float_or_none(a.get("anaerobicTrainingEffect"))
        vo2max = _float_or_none(a.get("vO2MaxValue"))
        training_load = _float_or_none(a.get("activityTrainingLoad"))
        training_effect_label = a.get("trainingEffectLabel")

        # Running dynamics (present for GPS run/trail activities with compatible device)
        ground_contact_ms = _int_or_none(a.get("avgGroundContactTime"))
        stride_length_m = _float_or_none(a.get("avgStrideLength"))
        vertical_oscillation_mm = _float_or_none(a.get("avgVerticalOscillation"))
        vertical_ratio_pct = _float_or_none(a.get("avgVerticalRatio"))
        avg_respiration = _float_or_none(a.get("averageRespirationValue"))

        recovery_s = a.get("recoveryTimeInSeconds")
        recovery_time_h = round(recovery_s / 3600, 1) if recovery_s else None

        # HR zones from activity detail (only fetch if needed)
        time_in_zones = None
        if activity_id and avg_hr:
            time_in_zones = _fetch_hr_zones(client, activity_id)

        # Parse date
        start_str_local = a.get("startTimeLocal") or a.get("startTimeGMT") or ""
        try:
            date = datetime.strptime(start_str_local[:19], "%Y-%m-%d %H:%M:%S")
        except (TypeError, ValueError):
            date = datetime.now()

        avg_pace = round(duration_min / distance_km, 2) if distance_km > 0 else None

        activities.append({
            "date": date,
            "type": TYPE_MAP.get(atype, "Run"),
            "name": a.get("activityName") or "Activity",
            "distance_km": distance_km,
            "duration_min": duration_min,
            "elevation_m": elevation_m,
            "avg_hr": avg_hr,
            "max_hr": max_hr,
            "avg_pace_min_km": avg_pace,
            "avg_cadence_spm": avg_cadence,
            "max_cadence_spm": max_cadence,
            "training_effect_aerobic": te_aerobic,
            "training_effect_anaerobic": te_anaerobic,
            "training_effect_label": training_effect_label,
            "training_load": training_load,
            "recovery_time_h": recovery_time_h,
            "ground_contact_ms": ground_contact_ms,
            "stride_length_m": stride_length_m,
            "vertical_oscillation_mm": vertical_oscillation_mm,
            "vertical_ratio_pct": vertical_ratio_pct,
            "avg_respiration": avg_respiration,
            "time_in_zones": time_in_zones,
            "vo2max_estimate": vo2max,
            "source": "garmin",
            "_garmin_id": activity_id,
        })

    activities.sort(key=lambda x: x["date"])
    return activities


def _fetch_hr_zones(client, activity_id: int) -> dict | None:
    """Fetch time in HR zones for one activity."""
    try:
        data = client.get_activity_hr_in_timezones(activity_id)
        if not data:
            return None
        zone_keys = ["z1", "z2", "z3", "z4", "z5"]
        result = {}
        for i, zone in enumerate(data[:5]):
            key = zone_keys[i] if i < len(zone_keys) else f"z{i+1}"
            result[key] = int(zone.get("secsInZone") or 0)
        return result if result else None
    except Exception:
        return None


# ---------------------------------------------------------------------------
# Wellness
# ---------------------------------------------------------------------------

def fetch_wellness_today(client) -> dict | None:  # craftsman-ignore: PY002
    """Fetch today's wellness: HRV, Body Battery, sleep, stress, RHR."""
    today = datetime.now().strftime("%Y-%m-%d")
    wellness: dict = {"date": today, "source": "garmin"}

    # HRV
    try:
        hrv = client.get_hrv_data(today)
        last_night = (hrv or {}).get("lastNight")
        weekly_avg = (hrv or {}).get("weeklyAvg")
        wellness["hrv_last_night_ms"] = _int_or_none(last_night)
        if last_night and weekly_avg:
            ratio = last_night / weekly_avg
            wellness["hrv_status"] = (
                "balanced" if ratio >= 0.9 else
                "unbalanced" if ratio >= 0.75 else
                "poor"
            )
        else:
            wellness["hrv_status"] = None
    except Exception:
        wellness["hrv_last_night_ms"] = None
        wellness["hrv_status"] = None

    # Body Battery
    try:
        bb_data = client.get_body_battery(today, today)
        if bb_data:
            # Returns list of [timestamp_ms, value] pairs
            values = [v[1] for v in (bb_data or []) if v and len(v) > 1 and v[1] is not None]
            wellness["body_battery_morning"] = max(values) if values else None
            wellness["body_battery_current"] = values[-1] if values else None
        else:
            wellness["body_battery_morning"] = None
            wellness["body_battery_current"] = None
    except Exception:
        wellness["body_battery_morning"] = None
        wellness["body_battery_current"] = None

    # Stress
    try:
        stress = client.get_stress_data(today)
        wellness["stress_avg"] = _int_or_none((stress or {}).get("avgStressLevel"))
    except Exception:
        wellness["stress_avg"] = None

    # Resting HR
    try:
        rhr = client.get_rhr_day(today)
        wellness["resting_hr_today"] = _int_or_none(
            (rhr or {}).get("allMetrics", {}).get("metricsMap", {})
            .get("WELLNESS_RESTING_HEART_RATE", [{}])[0]
            .get("value")
        )
    except Exception:
        wellness["resting_hr_today"] = None

    # Sleep (avec stades)
    try:
        sleep = client.get_sleep_data(today)
        daily = (sleep or {}).get("dailySleepDTO") or {}
        sleep_s = daily.get("sleepTimeSeconds")
        wellness["sleep_duration_h"] = round(sleep_s / 3600, 1) if sleep_s else None
        scores = daily.get("sleepScores") or {}
        overall = scores.get("overall") or {}
        wellness["sleep_score"] = _int_or_none(overall.get("value"))
        # Stades de sommeil
        deep_s = daily.get("deepSleepSeconds")
        light_s = daily.get("lightSleepSeconds")
        rem_s = daily.get("remSleepSeconds")
        wellness["sleep_deep_h"] = round(deep_s / 3600, 2) if deep_s else None
        wellness["sleep_light_h"] = round(light_s / 3600, 2) if light_s else None
        wellness["sleep_rem_h"] = round(rem_s / 3600, 2) if rem_s else None
    except Exception:
        wellness["sleep_duration_h"] = None
        wellness["sleep_score"] = None
        wellness["sleep_deep_h"] = None
        wellness["sleep_light_h"] = None
        wellness["sleep_rem_h"] = None

    # Training Readiness
    try:
        readiness_raw = client.get_training_readiness(today)
        if isinstance(readiness_raw, list):
            readiness_raw = readiness_raw[0] if readiness_raw else {}
        readiness_raw = readiness_raw or {}
        wellness["training_readiness_score"] = _int_or_none(readiness_raw.get("score"))
        wellness["training_readiness_feedback"] = readiness_raw.get("feedbackLongPhrase") or readiness_raw.get("feedbackPhrase")
    except Exception:
        wellness["training_readiness_score"] = None
        wellness["training_readiness_feedback"] = None

    # SpO2
    try:
        spo2 = client.get_spo2_data(today)
        spo2 = spo2 or {}
        avg_spo2 = (spo2.get("averageSpO2") or
                    spo2.get("averageSPO2") or
                    (spo2.get("spO2SleepSummary") or {}).get("averageSpO2"))
        wellness["spo2_avg_pct"] = _int_or_none(avg_spo2)
    except Exception:
        wellness["spo2_avg_pct"] = None

    # Respiration nocturne
    try:
        resp = client.get_respiration_data(today)
        resp = resp or {}
        avg_resp = resp.get("avgWakingRespirationValue") or resp.get("avgSleepRespirationValue")
        wellness["respiration_avg_brpm"] = _float_or_none(avg_resp)
    except Exception:
        wellness["respiration_avg_brpm"] = None

    # Return None if all wellness fields are empty
    has_data = any(
        wellness.get(k) is not None
        for k in ("hrv_last_night_ms", "body_battery_morning",
                  "resting_hr_today", "sleep_duration_h")
    )
    return wellness if has_data else None


# ---------------------------------------------------------------------------
# Strava enrichment
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Training status, race predictions, lactate threshold
# ---------------------------------------------------------------------------

def fetch_training_status(client) -> dict | None:
    today = datetime.now().strftime("%Y-%m-%d")
    try:
        raw = client.get_training_status(today)
        raw = raw or {}
        dto = raw.get("trainingStatusDTO") or raw
        status = dto.get("latestTrainingStatusType") or dto.get("trainingStatusType")
        load_ratio = _float_or_none(dto.get("trainingLoadRatio"))
        return {"status": status, "load_ratio": load_ratio} if status else None
    except Exception:
        return None


def fetch_race_predictions(client) -> dict | None:
    today = datetime.now()
    start_str = (today - timedelta(days=7)).strftime("%Y-%m-%d")
    end_str = today.strftime("%Y-%m-%d")
    try:
        raw = client.get_race_predictions(start_str, end_str)
        if not raw:
            return None
        if isinstance(raw, dict):
            raw = [raw]
        predictions = {}
        distance_labels = {
            5000: "5k", 10000: "10k", 21097: "half_marathon", 42195: "marathon"
        }
        for item in raw:
            dist = item.get("raceDistance") or item.get("distance")
            time_s = item.get("time") or item.get("predictedTime")
            if dist and time_s:
                label = distance_labels.get(int(dist))
                if label:
                    mins = int(time_s // 60)
                    secs = int(time_s % 60)
                    predictions[label] = f"{mins}:{secs:02d}"
        return predictions if predictions else None
    except Exception:
        return None


def fetch_lactate_threshold(client) -> dict | None:
    try:
        raw = client.get_lactate_threshold()
        raw = raw or {}
        dto = raw.get("lactateThresholdHeartRateDTO") or raw
        heart_rate = _int_or_none(dto.get("heartRate"))
        pace_s = dto.get("pace") or dto.get("paceMeterPerSecond")
        pace_min_km = None
        if pace_s:
            try:
                pace_min_km = round(1000 / float(pace_s) / 60, 2)
            except (TypeError, ZeroDivisionError):
                pass
        return {"hr_bpm": heart_rate, "pace_min_km": pace_min_km} if heart_rate else None
    except Exception:
        return None


def fetch_performance_scores(client) -> dict | None:
    today = datetime.now()
    start_str = (today - timedelta(days=7)).strftime("%Y-%m-%d")
    end_str = today.strftime("%Y-%m-%d")
    result = {}
    try:
        endurance = client.get_endurance_score(start_str, end_str)
        if endurance:
            latest = endurance[-1] if isinstance(endurance, list) else endurance
            score = (latest or {}).get("overallScore") or (latest or {}).get("score")
            result["endurance_score"] = _int_or_none(score)
    except Exception:
        pass
    try:
        hill = client.get_hill_score(start_str, end_str)
        if hill:
            latest = hill[-1] if isinstance(hill, list) else hill
            score = (latest or {}).get("overallScore") or (latest or {}).get("score")
            result["hill_score"] = _int_or_none(score)
    except Exception:
        pass
    return result if result else None


def enrich_with_strava(activities: list[dict]) -> list[dict]:  # craftsman-ignore: PY002
    """Fill None fields using Strava data. Garmin is source of truth."""
    try:
        import os
        os.environ["SILENCE_TOKEN_WARNINGS"] = "true"
        import strava_sync as ss

        strava_tokens_path = Path(__file__).parent / ".strava-tokens.json"
        if not strava_tokens_path.exists():
            print("  Strava: no tokens found, skipping enrichment.")
            return activities

        tokens = ss.load_tokens()
        client = ss.get_client(tokens)
        strava_acts = ss.fetch_activities(client, DEFAULT_DAYS + 2)
    except Exception as e:
        print(f"  Strava enrichment failed: {e}")
        return activities

    def _same_activity(g: dict, s: dict) -> bool:
        if abs((g["date"] - s["date"]).total_seconds()) > 7200:
            return False
        if g["distance_km"] == 0 or s["distance_km"] == 0:
            return False
        return abs(g["distance_km"] - s["distance_km"]) / g["distance_km"] < 0.05

    matched = 0
    for act in activities:
        for s_act in strava_acts:
            if _same_activity(act, s_act):
                if act["name"] in ("Activity", None) and s_act.get("name"):
                    act["name"] = s_act["name"]
                if act["avg_hr"] is None and s_act.get("avg_hr"):
                    act["avg_hr"] = s_act["avg_hr"]
                if act["max_hr"] is None and s_act.get("max_hr"):
                    act["max_hr"] = s_act["max_hr"]
                act["source"] = "garmin+strava"
                matched += 1
                break

    print(f"  Strava: {matched}/{len(activities)} activities enriched.")
    return activities


# ---------------------------------------------------------------------------
# Load
# ---------------------------------------------------------------------------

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


# ---------------------------------------------------------------------------
# ATHLETE.md I/O
# ---------------------------------------------------------------------------

def read_athlete_md() -> tuple[dict, str]:
    if not ATHLETE_PATH.exists():
        return {}, "\n# Notes\n\n## Blessures\n- Aucune\n\n## Contraintes\n\n"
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
            "avg_cadence_spm", "max_cadence_spm",
            "training_effect_aerobic", "training_effect_anaerobic",
            "training_effect_label", "training_load", "recovery_time_h",
            "vo2max_estimate",
            "ground_contact_ms", "stride_length_m",
            "vertical_oscillation_mm", "vertical_ratio_pct",
            "avg_respiration",
        ):
            val = a.get(field)
            if val is not None:
                entry[field] = val
        if a.get("time_in_zones"):
            entry["time_in_zones"] = a["time_in_zones"]
        entry["source"] = a.get("source", "garmin")
        result.append(entry)
    return result


# ---------------------------------------------------------------------------
# coach-context.yaml
# ---------------------------------------------------------------------------

COACH_CONTEXT_PATH = Path(__file__).parent.parent / "coach-context.yaml"


def write_coach_context(yaml_data: dict, activities: list[dict]) -> None:  # craftsman-ignore: PY002
    """Génère coach-context.yaml — fichier compact (~500 tokens) pour démarrage rapide.

    Contient : sport, zones, race, load EWMA, dernière activité, wellness,
    training_status, race_predictions, lactate_threshold, performance_scores.
    Lu en début de session par le coach au lieu de ATHLETE.md complet.
    """
    load = yaml_data.get("load", {})
    wellness = yaml_data.get("wellness_today", {})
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
        time_in_zones = last.get("time_in_zones")
        if time_in_zones:
            last_act["time_in_zones"] = time_in_zones

    ctx = {
        "generated": datetime.now().strftime("%Y-%m-%d"),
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
        "wellness": {
            "date": wellness.get("date"),
            "hrv_ms": wellness.get("hrv_last_night_ms"),
            "hrv_status": wellness.get("hrv_status"),
            "body_battery_morning": wellness.get("body_battery_morning"),
            "body_battery_current": wellness.get("body_battery_current"),
            "sleep_h": wellness.get("sleep_duration_h"),
            "sleep_score": wellness.get("sleep_score"),
            "sleep_deep_h": wellness.get("sleep_deep_h"),
            "sleep_light_h": wellness.get("sleep_light_h"),
            "sleep_rem_h": wellness.get("sleep_rem_h"),
            "stress_avg": wellness.get("stress_avg"),
            "resting_hr_today": wellness.get("resting_hr_today"),
            "training_readiness_score": wellness.get("training_readiness_score"),
            "training_readiness_feedback": wellness.get("training_readiness_feedback"),
            "spo2_avg_pct": wellness.get("spo2_avg_pct"),
            "respiration_avg_brpm": wellness.get("respiration_avg_brpm"),
        } if wellness else None,
        "race": {
            "name": race.get("name") if isinstance(race, dict) else yaml_data.get("race"),
            "date": str(yaml_data.get("race", {}).get("date", "")) if isinstance(yaml_data.get("race"), dict) else None,
            "distance_km": race.get("distance_km") if isinstance(race, dict) else None,
            "elevation_m": race.get("elevation_gain_m") if isinstance(race, dict) else None,
            "objective": race.get("objective") if isinstance(race, dict) else None,
        } if race else None,
        "training_status": yaml_data.get("training_status"),
        "race_predictions": yaml_data.get("race_predictions"),
        "lactate_threshold": yaml_data.get("lactate_threshold"),
        "performance_scores": yaml_data.get("performance_scores"),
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

    parser = argparse.ArgumentParser(description="Sync Garmin Connect → ATHLETE.md")
    parser.add_argument("--days", type=int, default=DEFAULT_DAYS)
    parser.add_argument(
        "--enrich-strava", action="store_true",
        help="Enrich Garmin data with Strava (names, missing HR)",
    )
    args = parser.parse_args()

    print(f"=== Garmin Sync ({args.days} days) ===\n")

    client = load_client()
    print(f"  Authenticated as: {getattr(client, 'display_name', 'unknown')}\n")

    print(f"  Fetching activities (last {args.days} days)...")
    activities = fetch_activities(client, args.days)
    print(f"  Found {len(activities)} run/trail/walk/hike activities.\n")

    if args.enrich_strava and activities:
        print("  Enriching with Strava...")
        activities = enrich_with_strava(activities)
        print()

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

    # Annoter chaque activité avec son sport déduit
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

    print("  Fetching wellness (HRV, Body Battery, sleep, stress, readiness)...")
    wellness = fetch_wellness_today(client)
    if wellness:
        yaml_data["wellness_today"] = wellness
        # Propagate resting HR to top-level profile field
        if wellness.get("resting_hr_today"):
            yaml_data["resting_hr"] = wellness["resting_hr_today"]
        print("  Wellness: OK")
    else:
        print("  Wellness: not available yet for today")

    print("  Fetching training status...")
    training_status = fetch_training_status(client)
    if training_status:
        yaml_data["training_status"] = training_status
        print(f"  Training status: {training_status.get('status')}")

    print("  Fetching race predictions...")
    race_predictions = fetch_race_predictions(client)
    if race_predictions:
        yaml_data["race_predictions"] = race_predictions
        print(f"  Race predictions: {list(race_predictions.keys())}")

    print("  Fetching lactate threshold...")
    lactate_threshold = fetch_lactate_threshold(client)
    if lactate_threshold:
        yaml_data["lactate_threshold"] = lactate_threshold
        print(f"  Lactate threshold: {lactate_threshold.get('hr_bpm')} bpm")

    print("  Fetching performance scores (endurance, hill)...")
    performance_scores = fetch_performance_scores(client)
    if performance_scores:
        yaml_data["performance_scores"] = performance_scores
        print(f"  Performance scores: {performance_scores}")

    write_athlete_md(yaml_data, md_body)
    write_coach_context(yaml_data, activities)

    # Summary
    last = activities[-1]
    cad = last.get("avg_cadence_spm")
    print(f"\n  Activities synced : {len(activities)}")
    print(f"  Weekly volume     : {weekly['km']} km (DE {weekly['de_km']} km) / {weekly['elevation_m']} m D+")
    print(f"  ACWR rolling      : {interpret_acwr(acwr)}")
    print(f"  ACWR EWMA         : {interpret_acwr(ewma['acwr'])}")
    polar_ok = "✓" if distribution["polarization_ok"] else "⚠"
    print(f"  80/20 distribution: {polar_ok} easy {distribution['easy_pct']}% · quality {distribution['quality_pct']}% · gray {distribution['gray_pct']}%")
    print(
        f"  Last activity     : {last['date'].strftime('%Y-%m-%d')} — "
        f"{last['distance_km']} km, avg HR {last['avg_hr'] or 'N/A'}"
        + (f", cadence {cad} spm" if cad else "")
    )
    if wellness:
        parts = []
        if wellness.get("hrv_last_night_ms"):
            parts.append(f"HRV {wellness['hrv_last_night_ms']} ms ({wellness.get('hrv_status', '?')})")
        if wellness.get("body_battery_morning"):
            parts.append(f"Body Battery {wellness['body_battery_morning']}")
        if wellness.get("sleep_duration_h"):
            parts.append(f"Sleep {wellness['sleep_duration_h']}h")
        if parts:
            print(f"  Wellness          : {' · '.join(parts)}")

    if acwr and acwr > 1.3:
        print(f"\n  ⚠ ACWR {acwr} > 1.3 — consider reducing load")
    if acwr and acwr < 0.8:
        print(f"\n  ⚠ ACWR {acwr} < 0.8 — under-stimulated")

    print(f"\n  ATHLETE.md updated at {ATHLETE_PATH}")
    print(f"  coach-context.yaml updated at {COACH_CONTEXT_PATH}")


if __name__ == "__main__":
    main()
