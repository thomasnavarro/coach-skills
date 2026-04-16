"""Training load calculations: sRPE, ACWR, weekly volume.

All math lives here — not in the LLM. Imported by strava-sync.py.
"""

from __future__ import annotations

from datetime import datetime, timedelta


def estimate_rpe(avg_hr: float, resting_hr: float, max_hr: float) -> float:
    """Estimate RPE (1–10) from average heart rate using HR reserve.

    Formula: RPE ≈ (avg_hr - resting_hr) / (max_hr - resting_hr) × 10
    Clamped to [1, 10].
    """
    if max_hr <= resting_hr:
        return 5.0  # Fallback if zones are misconfigured
    ratio = (avg_hr - resting_hr) / (max_hr - resting_hr)
    return max(1.0, min(10.0, round(ratio * 10, 1)))


def compute_srpe(duration_min: float, rpe: float) -> float:
    """Session RPE load = duration (min) × RPE (1–10)."""
    return round(duration_min * rpe, 1)


def compute_acwr(
    activities: list[dict],
    today: datetime | None = None,
) -> float | None:
    """Acute:Chronic Workload Ratio from activity list.

    Each activity dict must have: 'date' (datetime), 'srpe' (float).
    Acute = sum sRPE last 7 days.
    Chronic = average weekly sRPE over last 28 days.
    ACWR = Acute / Chronic.

    Returns None if no chronic load (< 21 days of data).
    """
    if not activities:
        return None

    if today is None:
        today = datetime.now()

    cutoff_7 = today - timedelta(days=7)
    cutoff_28 = today - timedelta(days=28)

    acute = sum(a["srpe"] for a in activities if a["date"] >= cutoff_7)
    chronic_activities = [a for a in activities if a["date"] >= cutoff_28]
    chronic_total = sum(a["srpe"] for a in chronic_activities)

    # Need at least 21 days of data for meaningful chronic
    if not chronic_activities:
        return None

    # Chronic = total load / 4 weeks, then ACWR = acute / chronic_weekly
    chronic_weekly = chronic_total / 4
    if chronic_weekly == 0:
        return None

    return round(acute / chronic_weekly, 2)


def compute_weekly_volume(
    activities: list[dict],
    today: datetime | None = None,
) -> dict:
    """Volume for the current week (Monday to Sunday).

    Each activity dict must have: 'date', 'distance_km', 'elevation_m'.

    Returns: {'km': float, 'elevation_m': float, 'count': int}
    """
    if today is None:
        today = datetime.now()

    # Monday of current week
    monday = today - timedelta(days=today.weekday())
    monday = monday.replace(hour=0, minute=0, second=0, microsecond=0)

    week_activities = [a for a in activities if a["date"] >= monday]

    return {
        "km": round(sum(a.get("distance_km", 0) for a in week_activities), 1),
        "elevation_m": round(
            sum(a.get("elevation_m", 0) for a in week_activities)
        ),
        "count": len(week_activities),
    }


def compute_zones(resting_hr: float, max_hr: float) -> dict:
    """5-zone model using Karvonen (Heart Rate Reserve).

    Zone boundaries (%HRR): Z1 50-60, Z2 60-70, Z3 70-80, Z4 80-88, Z5 88-100.
    Formula: HR = resting_hr + (max_hr - resting_hr) × %intensity
    """
    hrr = max_hr - resting_hr
    boundaries = {
        "z1": (0.50, 0.60),
        "z2": (0.60, 0.70),
        "z3": (0.70, 0.80),
        "z4": (0.80, 0.88),
        "z5": (0.88, 1.00),
    }
    zones = {}
    for zone, (lo, hi) in boundaries.items():
        zones[zone] = [
            round(resting_hr + hrr * lo),
            round(resting_hr + hrr * hi),
        ]
    return zones


def interpret_acwr(acwr: float | None) -> str:
    """Human-readable ACWR interpretation."""
    if acwr is None:
        return "insufficient data (< 28 days)"
    if acwr < 0.8:
        return f"{acwr} — under-stimulated, ramp cautiously"
    if acwr <= 1.3:
        return f"{acwr} — sweet spot, proceed as planned"
    if acwr <= 1.5:
        return f"{acwr} — elevated risk, reduce 10-20% next week"
    return f"{acwr} — HIGH RISK, cut 30%+, no quality"
