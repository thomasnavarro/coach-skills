"""Data layer — reads YAML/MD files from PROJECT_ROOT.

All file I/O lives here. Never crashes: returns safe defaults when files are
absent or malformed.
"""

from __future__ import annotations

from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Optional

import yaml

PROJECT_ROOT = Path(__file__).parent.parent


# ---------------------------------------------------------------------------
# Loaders
# ---------------------------------------------------------------------------


def load_coach_context() -> dict:
    """Load coach-context.yaml.

    Returns {} with ``_missing=True`` if the file is absent or unparseable.
    """
    path = PROJECT_ROOT / "coach-context.yaml"
    if not path.exists():
        return {"_missing": True}
    try:
        with path.open("r", encoding="utf-8") as fh:
            data = yaml.safe_load(fh)
        if not isinstance(data, dict):
            return {"_missing": True}
        return data
    except Exception:
        return {"_missing": True}


def load_athlete_activities() -> list[dict]:
    """Parse ATHLETE.md YAML front-matter and return ``recent_activities``.

    Splits on the first and second ``---`` fence, parses the block in between
    as YAML, and extracts the ``recent_activities`` list.

    Returns ``[]`` if the file is absent, the activities key is missing, or
    any parsing error occurs.
    """
    path = PROJECT_ROOT / "ATHLETE.md"
    if not path.exists():
        return []
    try:
        raw = path.read_text(encoding="utf-8")
        # Strip optional leading newlines / BOM
        raw = raw.lstrip("﻿")
        if not raw.startswith("---"):
            return []
        # Find the closing '---'
        end = raw.find("\n---", 3)
        if end == -1:
            return []
        front_matter = raw[3:end].strip()
        data = yaml.safe_load(front_matter)
        if not isinstance(data, dict):
            return []
        activities = data.get("recent_activities", [])
        if not isinstance(activities, list):
            return []
        return activities
    except Exception:
        return []


def load_plan_md() -> str:
    """Read PLAN.md as raw text. Returns ``''`` if absent."""
    path = PROJECT_ROOT / "PLAN.md"
    if not path.exists():
        return ""
    try:
        return path.read_text(encoding="utf-8")
    except Exception:
        return ""


# ---------------------------------------------------------------------------
# Status helpers
# ---------------------------------------------------------------------------


def acwr_status(acwr: Optional[float]) -> str:
    """Translate ACWR value to a named risk band.

    Returns one of: ``'low'`` | ``'ok'`` | ``'risk'`` | ``'high'`` |
    ``'unknown'``.
    """
    if acwr is None:
        return "unknown"
    if acwr < 0.8:
        return "low"
    if acwr <= 1.3:
        return "ok"
    if acwr <= 1.5:
        return "risk"
    return "high"


def race_days_remaining(race: Optional[dict]) -> Optional[int]:
    """Return the number of days until the race date.

    Returns ``None`` if *race* is ``None``, the ``date`` key is absent, or
    the date is today / in the past.
    """
    if not race:
        return None
    raw_date = race.get("date")
    if not raw_date:
        return None
    try:
        if isinstance(raw_date, date):
            race_date = raw_date
        else:
            race_date = date.fromisoformat(str(raw_date))
    except (ValueError, TypeError):
        return None
    delta = (race_date - date.today()).days
    return delta if delta > 0 else None


# ---------------------------------------------------------------------------
# Chart data builder
# ---------------------------------------------------------------------------


def _classify_activity_by_hr(avg_hr: Optional[float], zones: dict) -> str:
    """Return ``'easy'``, ``'gray'``, or ``'quality'`` based on avg HR vs zones."""
    if avg_hr is None:
        return "easy"
    z3_low = zones.get("z3", [0, 9999])[0]
    z4_low = zones.get("z4", [0, 9999])[0]
    if avg_hr < z3_low:
        return "easy"
    if avg_hr < z4_low:
        return "gray"
    return "quality"


def _activity_intensity_seconds(
    activity: dict, zones: dict
) -> tuple[float, float, float]:
    """Return ``(easy_s, gray_s, quality_s)`` for one activity.

    Prefers ``time_in_zones`` when available; falls back to classifying the
    whole duration by ``avg_hr``.
    """
    tiz = activity.get("time_in_zones")
    if tiz and isinstance(tiz, dict):
        easy_s = float(tiz.get("z1", 0) or 0) + float(tiz.get("z2", 0) or 0)
        gray_s = float(tiz.get("z3", 0) or 0)
        quality_s = float(tiz.get("z4", 0) or 0) + float(tiz.get("z5", 0) or 0)
        return easy_s, gray_s, quality_s

    # Fallback: use duration + avg_hr classification
    duration_s = float(activity.get("duration_min", 0) or 0) * 60.0
    category = _classify_activity_by_hr(activity.get("avg_hr"), zones)
    if category == "easy":
        return duration_s, 0.0, 0.0
    if category == "gray":
        return 0.0, duration_s, 0.0
    return 0.0, 0.0, duration_s


def _compute_de(
    distance_km: float, elevation_m: float, sport: str
) -> float:
    """Distance Équivalente (Minetti 2002)."""
    if sport in ("trail", "vtt"):
        return round(distance_km + elevation_m / 100.0, 2)
    if sport == "velo_route":
        return round(distance_km / 3.0 + elevation_m / 100.0, 2)
    # running (and default)
    return round(float(distance_km), 2)


def build_chart_data(activities: list[dict], ctx: dict) -> dict:
    """Build data structures ready for Chart.js consumption.

    Parameters
    ----------
    activities:
        List of activity dicts from ``load_athlete_activities()``.
    ctx:
        Loaded ``coach-context.yaml`` dict from ``load_coach_context()``.

    Returns
    -------
    dict with keys:
        ``labels_28d``, ``daily_srpe``, ``daily_km``, ``weeks``,
        ``acwr_acute``, ``acwr_chronic``, ``hrv_ms``, ``hrv_status``.
    """
    today = date.today()
    sport: str = ctx.get("sport", "running")
    zones: dict = ctx.get("zones", {})

    load_ctx: dict = ctx.get("load", {}) if isinstance(ctx.get("load"), dict) else {}
    wellness_ctx: dict = (
        ctx.get("wellness", {}) if isinstance(ctx.get("wellness"), dict) else {}
    )

    # ------------------------------------------------------------------
    # Build a lookup: ISO date string → list[activity]
    # ------------------------------------------------------------------
    by_date: dict[str, list[dict]] = {}
    for act in activities:
        raw_d = act.get("date")
        if not raw_d:
            continue
        try:
            if isinstance(raw_d, date):
                d_str = raw_d.isoformat()
            else:
                d_str = date.fromisoformat(str(raw_d)).isoformat()
        except (ValueError, TypeError):
            continue
        by_date.setdefault(d_str, []).append(act)

    # ------------------------------------------------------------------
    # 28-day daily series (index 0 = oldest, index 27 = today)
    # ------------------------------------------------------------------
    labels_28d: list[str] = []
    daily_srpe: list[float] = []
    daily_km: list[float] = []

    for offset in range(27, -1, -1):
        d = today - timedelta(days=offset)
        d_str = d.isoformat()
        labels_28d.append(d_str)

        day_acts = by_date.get(d_str, [])
        srpe_sum = sum(float(a.get("srpe") or 0) for a in day_acts)
        km_sum = sum(float(a.get("distance_km") or 0) for a in day_acts)
        daily_srpe.append(round(srpe_sum, 1))
        daily_km.append(round(km_sum, 2))

    # ------------------------------------------------------------------
    # Weekly breakdown: 4 ISO weeks (Mon→Sun), newest last
    # ------------------------------------------------------------------
    # Find the Monday of the current week
    current_monday = today - timedelta(days=today.weekday())
    weeks: list[dict] = []

    for week_idx in range(3, -1, -1):
        # week_idx 3 = 4 weeks ago … 0 = current week
        wk_monday = current_monday - timedelta(weeks=week_idx)
        wk_sunday = wk_monday + timedelta(days=6)

        # Label
        if week_idx == 0:
            label = "S-1 (en cours)"
        else:
            label = f"S-{week_idx + 1}"

        # Gather activities in this Mon–Sun window
        wk_acts: list[dict] = []
        for offset2 in range(7):
            d = wk_monday + timedelta(days=offset2)
            wk_acts.extend(by_date.get(d.isoformat(), []))

        km = round(sum(float(a.get("distance_km") or 0) for a in wk_acts), 1)
        elev = round(sum(float(a.get("elevation_m") or 0) for a in wk_acts))
        de_km = round(
            sum(
                _compute_de(
                    float(a.get("distance_km") or 0),
                    float(a.get("elevation_m") or 0),
                    sport,
                )
                for a in wk_acts
            ),
            1,
        )

        # Intensity distribution for the week
        easy_total = gray_total = quality_total = 0.0
        for act in wk_acts:
            e, g, q = _activity_intensity_seconds(act, zones)
            easy_total += e
            gray_total += g
            quality_total += q

        total_s = easy_total + gray_total + quality_total
        if total_s > 0:
            easy_pct = round(easy_total / total_s * 100, 1)
            gray_pct = round(gray_total / total_s * 100, 1)
            quality_pct = round(quality_total / total_s * 100, 1)
        else:
            easy_pct = gray_pct = quality_pct = 0.0

        weeks.append(
            {
                "label": label,
                "km": km,
                "de_km": de_km,
                "elevation_m": elev,
                "easy_pct": easy_pct,
                "quality_pct": quality_pct,
                "gray_pct": gray_pct,
            }
        )

    # Weeks list: oldest first (S-4 … S-1)
    weeks = list(reversed(weeks))

    return {
        "labels_28d": labels_28d,
        "daily_srpe": daily_srpe,
        "daily_km": daily_km,
        "weeks": weeks,
        "acwr_acute": float(load_ctx.get("acute_load_7d") or 0),
        "acwr_chronic": float(load_ctx.get("chronic_load_28d") or 0),
        "hrv_ms": wellness_ctx.get("hrv_ms"),
        "hrv_status": wellness_ctx.get("hrv_status"),
    }
