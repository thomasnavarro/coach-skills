#!/usr/bin/env python3
"""Pull recent activities from Strava and update ATHLETE.md.

Usage: python scripts/strava-sync.py [--days 28]
"""

from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Silence stravalib env var warnings (we handle tokens via file)
os.environ["SILENCE_TOKEN_WARNINGS"] = "true"

# Ensure compute_load is importable when run from project root
sys.path.insert(0, str(Path(__file__).parent))

import yaml
from stravalib.client import Client

from compute_load import (
    compute_acwr,
    compute_srpe,
    compute_weekly_volume,
    compute_zones,
    estimate_rpe,
    interpret_acwr,
)

TOKENS_PATH = Path(__file__).parent / ".strava-tokens.json"
ATHLETE_PATH = Path(__file__).parent.parent / "ATHLETE.md"
DEFAULT_DAYS = 28


def load_tokens() -> dict:
    if not TOKENS_PATH.exists():
        print("Error: No tokens found. Run strava-auth.py first.")
        sys.exit(1)
    return json.loads(TOKENS_PATH.read_text())


def save_tokens(tokens: dict) -> None:
    TOKENS_PATH.write_text(json.dumps(tokens, indent=2))


def get_client(tokens: dict) -> Client:
    """Create a stravalib Client, refreshing token if needed."""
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
        # Skip non-run activities (bike, swim, etc.) — keep Run, TrailRun, Walk
        atype = a.type.root if a.type else "Run"
        if atype not in ("Run", "TrailRun", "Walk", "Hike", "VirtualRun"):
            continue

        # Convert stravalib units to plain numbers
        distance_km = round(float(a.distance) / 1000, 2) if a.distance else 0
        duration_min = round(float(a.moving_time) / 60, 1) if a.moving_time else 0
        elevation_m = round(float(a.total_elevation_gain)) if a.total_elevation_gain else 0
        avg_hr = float(a.average_heartrate) if a.average_heartrate else None
        max_hr = int(a.max_heartrate) if a.max_heartrate else None

        # Use local date for display
        date = a.start_date_local or a.start_date
        if date and date.tzinfo:
            date = date.replace(tzinfo=None)

        avg_pace = round(duration_min / distance_km, 2) if distance_km > 0 else None

        activities.append({
            "date": date,
            "type": atype,
            "name": a.name,
            "distance_km": distance_km,
            "duration_min": duration_min,
            "elevation_m": elevation_m,
            "avg_hr": avg_hr,
            "max_hr": max_hr,
            "avg_pace_min_km": avg_pace,
        })

    # Sort oldest first (for display in ATHLETE.md)
    activities.sort(key=lambda x: x["date"])
    return activities


def enrich_with_load(
    activities: list[dict], resting_hr: float, max_hr: float
) -> list[dict]:
    """Add sRPE to each activity that has HR data."""
    for a in activities:
        if a["avg_hr"] and max_hr > resting_hr:
            rpe = estimate_rpe(a["avg_hr"], resting_hr, max_hr)
            a["rpe"] = rpe
            a["srpe"] = compute_srpe(a["duration_min"], rpe)
        else:
            # Fallback: estimate RPE 4 for easy, 6 for longer/harder
            fallback_rpe = 4.0 if a["duration_min"] < 60 else 6.0
            a["rpe"] = fallback_rpe
            a["srpe"] = compute_srpe(a["duration_min"], fallback_rpe)
    return activities


def read_athlete_md() -> tuple[dict, str]:
    """Read ATHLETE.md, return (yaml_data, markdown_body).

    If the file doesn't exist, return empty defaults.
    """
    if not ATHLETE_PATH.exists():
        return {}, "\n# Notes\n\n## Injuries\n- None\n\n## Constraints\n\n## History\n"

    content = ATHLETE_PATH.read_text()

    # Split YAML front matter from markdown body
    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            yaml_data = yaml.safe_load(parts[1]) or {}
            md_body = parts[2]
            return yaml_data, md_body

    return {}, content


def write_athlete_md(yaml_data: dict, md_body: str) -> None:
    """Write ATHLETE.md with YAML front matter + markdown body."""
    yaml_str = yaml.dump(yaml_data, default_flow_style=False, allow_unicode=True, sort_keys=False)
    content = f"---\n{yaml_str}---\n{md_body}"
    ATHLETE_PATH.write_text(content)


def build_recent_activities_yaml(activities: list[dict]) -> list[dict]:
    """Format activities for YAML serialization."""
    result = []
    for a in activities:
        entry = {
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
        result.append(entry)
    return result


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Sync Strava → ATHLETE.md")
    parser.add_argument("--days", type=int, default=DEFAULT_DAYS)
    args = parser.parse_args()

    print(f"=== Strava Sync ({args.days} days) ===\n")

    # Load tokens and create client
    tokens = load_tokens()
    client = get_client(tokens)

    # Fetch activities
    print(f"  Fetching activities (last {args.days} days)...")
    activities = fetch_activities(client, args.days)
    print(f"  Found {len(activities)} run/trail/walk activities.\n")

    if not activities:
        print("  No activities found. ATHLETE.md not updated.")
        return

    # Read existing ATHLETE.md
    yaml_data, md_body = read_athlete_md()

    # Get HR params for load calculation
    resting_hr = yaml_data.get("resting_hr", 50)
    max_hr_val = yaml_data.get("max_hr", 190)

    # Check if we have observed max HR from activities
    observed_max = max(
        (a["max_hr"] for a in activities if a["max_hr"]), default=None
    )
    if observed_max and observed_max > max_hr_val:
        print(f"  ⚠ Observed max HR ({observed_max}) > configured ({max_hr_val})")
        print(f"    Updating max_hr to {observed_max}")
        max_hr_val = observed_max
        yaml_data["max_hr"] = observed_max

    # Enrich with load data
    activities = enrich_with_load(activities, resting_hr, max_hr_val)

    # Compute aggregates
    now = datetime.now()
    acwr = compute_acwr(activities, now)
    weekly = compute_weekly_volume(activities, now)

    # Compute 7-day and 28-day totals for display
    cutoff_7 = now - timedelta(days=7)
    acute_load = sum(a["srpe"] for a in activities if a["date"] >= cutoff_7)
    chronic_load = sum(a["srpe"] for a in activities) / 4

    # Recompute zones (Karvonen)
    zones = compute_zones(resting_hr, max_hr_val)
    zones["source"] = "estimated"
    zones["updated"] = now.strftime("%Y-%m-%d")
    zones["method"] = f"Karvonen (HRR = {max_hr_val} - {resting_hr} = {max_hr_val - resting_hr})"
    yaml_data["zones"] = zones

    # Update YAML data
    yaml_data["load"] = {
        "updated": now.strftime("%Y-%m-%d"),
        "acwr": acwr,
        "acute_load_7d": round(acute_load, 1),
        "chronic_load_28d": round(chronic_load, 1),
        "weekly_volume_km": weekly["km"],
        "weekly_elevation_m": weekly["elevation_m"],
    }
    yaml_data["recent_activities"] = build_recent_activities_yaml(activities)

    # Write back
    write_athlete_md(yaml_data, md_body)

    # Print summary
    last = activities[-1]
    print(f"  Activities synced: {len(activities)}")
    print(f"  Weekly volume: {weekly['km']} km / {weekly['elevation_m']} m D+")
    print(f"  ACWR: {interpret_acwr(acwr)}")
    print(f"  Last activity: {last['date'].strftime('%Y-%m-%d')} — "
          f"{last['distance_km']} km, avg HR {last['avg_hr'] or 'N/A'}")

    # Alerts
    if acwr and acwr > 1.3:
        print(f"\n  ⚠ ACWR {acwr} > 1.3 — consider reducing load")
    if acwr and acwr < 0.8:
        print(f"\n  ⚠ ACWR {acwr} < 0.8 — under-stimulated")

    print(f"\n  ATHLETE.md updated at {ATHLETE_PATH}")


if __name__ == "__main__":
    main()
