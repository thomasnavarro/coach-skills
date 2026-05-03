"""Training load calculations: sRPE, ACWR, weekly volume.

All math lives here — not in the LLM. Imported by garmin_sync.py.
"""

from __future__ import annotations

import math
from datetime import datetime, timedelta


def estimate_rpe(avg_hr: float, resting_hr: float, max_hr: float) -> float:
    """Estimate RPE (1–10) from average heart rate using HR reserve.

    Formula: RPE ≈ (avg_hr - resting_hr) / (max_hr - resting_hr) × 10
    Clamped to [1, 10].
    This is a fallback — prefer athlete-reported RPE 30 min post-session.
    """
    if max_hr <= resting_hr:
        return 5.0  # Fallback if zones are misconfigured
    ratio = (avg_hr - resting_hr) / (max_hr - resting_hr)
    return max(1.0, min(10.0, round(ratio * 10, 1)))


def compute_srpe(duration_min: float, rpe: float) -> float:
    """Session RPE load = duration (min) × RPE (1–10)."""
    return round(duration_min * rpe, 1)


def compute_equivalent_distance(
    distance_km: float,
    elevation_m: float,
    sport: str = "trail",
) -> float:
    """Distance Équivalente (DE) — normalise l'effort dénivelé.

    Basé sur Minetti et al. 2002 (coût énergétique montée/descente).

    trail / vtt : DE = distance_km + elevation_m / 100
        (1 km D+ ≈ 100 m de distance horizontale)
    velo_route  : DE = distance_km / 3 + elevation_m / 100
        (vélo = effort ~3× moins coûteux à plat)
    running     : DE = distance_km (plat uniquement, D+ faible)
    """
    if sport in ("trail", "vtt"):
        return round(distance_km + elevation_m / 100, 2)
    elif sport == "velo_route":
        return round(distance_km / 3 + elevation_m / 100, 2)
    else:  # running
        return round(float(distance_km), 2)


def compute_acwr(  # craftsman-ignore: PY002
    activities: list[dict],
    today: datetime | None = None,
) -> float | None:
    """Acute:Chronic Workload Ratio — rolling window (méthode simple).

    Each activity dict must have: 'date' (datetime), 'srpe' (float).
    Acute = sum sRPE last 7 days.
    Chronic = average weekly sRPE over last 28 days.
    ACWR = Acute / Chronic.

    Returns None if no chronic load (< 21 days of data).
    Préférer compute_acwr_ewma() pour plus de précision.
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

    if not chronic_activities:
        return None

    chronic_weekly = chronic_total / 4
    if chronic_weekly == 0:
        return None

    return round(acute / chronic_weekly, 2)


def compute_acwr_ewma(  # craftsman-ignore: PY002
    activities: list[dict],
    today: datetime | None = None,
) -> dict:
    """ACWR via EWMA — Hulin et al. 2016 (méthode recommandée).

    λ_a = 1 - exp(-1/7)  ≈ 0.1335  (fenêtre aiguë ~7 j)
    λ_c = 1 - exp(-1/28) ≈ 0.0351  (fenêtre chronique ~28 j)

    Itère jour par jour depuis la première activité jusqu'à today.
    Charge quotidienne = somme des sRPE du jour (0 si jour de repos).

    Returns: {
        'acute': float,       # EWMA charge aiguë
        'chronic': float,     # EWMA charge chronique
        'acwr': float | None, # ratio (None si chronic == 0)
        'method': 'ewma'
    }
    """
    if not activities:
        return {"acute": 0.0, "chronic": 0.0, "acwr": None, "method": "ewma"}

    if today is None:
        today = datetime.now()

    lambda_a = 1 - math.exp(-1 / 7)
    lambda_c = 1 - math.exp(-1 / 28)

    # Index sRPE par date (date seule, sans heure)
    load_by_date: dict[datetime, float] = {}
    for a in activities:
        day = a["date"].replace(hour=0, minute=0, second=0, microsecond=0)
        load_by_date[day] = load_by_date.get(day, 0.0) + a.get("srpe", 0.0)

    first_day = min(load_by_date.keys())
    ewma_a = 0.0
    ewma_c = 0.0
    current = first_day

    while current <= today.replace(hour=0, minute=0, second=0, microsecond=0):
        daily_load = load_by_date.get(current, 0.0)
        ewma_a = lambda_a * daily_load + (1 - lambda_a) * ewma_a
        ewma_c = lambda_c * daily_load + (1 - lambda_c) * ewma_c
        current += timedelta(days=1)

    acwr = round(ewma_a / ewma_c, 2) if ewma_c > 0 else None

    return {
        "acute": round(ewma_a, 1),
        "chronic": round(ewma_c, 1),
        "acwr": acwr,
        "method": "ewma",
    }


def compute_intensity_distribution(  # craftsman-ignore: PY002
    activities: list[dict],
    today: datetime | None = None,
    days: int = 7,
) -> dict:
    """Distribution d'intensité sur N jours — modèle polarisé Seiler 80/20.

    Chaque activité doit avoir 'time_in_zones': {z1, z2, z3, z4, z5} (secondes).

    Retourne:
        easy_pct   : % Z1+Z2 (cible ≥ 80%)
        quality_pct: % Z4+Z5 (cible ≤ 20%)
        gray_pct   : % Z3 (zone grise, minimiser)
        total_sec  : temps total analysé
        polarization_ok: bool (easy >= 75% ET gray <= 20%)
    """
    if today is None:
        today = datetime.now()

    cutoff = today - timedelta(days=days)
    recent = [a for a in activities if a.get("date") and a["date"] >= cutoff]

    totals = {"z1": 0, "z2": 0, "z3": 0, "z4": 0, "z5": 0}
    for act in recent:
        zones = act.get("time_in_zones", {})
        for z in totals:
            totals[z] += zones.get(z, 0)

    total_sec = sum(totals.values())
    if total_sec == 0:
        return {
            "easy_pct": 0.0,
            "quality_pct": 0.0,
            "gray_pct": 0.0,
            "total_sec": 0,
            "polarization_ok": False,
        }

    easy = totals["z1"] + totals["z2"]
    quality = totals["z4"] + totals["z5"]
    gray = totals["z3"]

    easy_pct = round(easy / total_sec * 100, 1)
    quality_pct = round(quality / total_sec * 100, 1)
    gray_pct = round(gray / total_sec * 100, 1)

    return {
        "easy_pct": easy_pct,
        "quality_pct": quality_pct,
        "gray_pct": gray_pct,
        "total_sec": total_sec,
        "polarization_ok": easy_pct >= 75 and gray_pct <= 20,
    }


def compute_weekly_volume(  # craftsman-ignore: PY002
    activities: list[dict],
    today: datetime | None = None,
    sport: str = "trail",
) -> dict:
    """Volume semaine en cours (lundi → dimanche).

    Chaque activité doit avoir: 'date', 'distance_km', 'elevation_m'.

    Retourne: {
        'km': float,
        'elevation_m': float,
        'de_km': float,     # Distance Équivalente (Minetti)
        'count': int
    }
    """
    if today is None:
        today = datetime.now()

    monday = today - timedelta(days=today.weekday())
    monday = monday.replace(hour=0, minute=0, second=0, microsecond=0)

    week_activities = [a for a in activities if a["date"] >= monday]

    total_de = sum(
        compute_equivalent_distance(
            a.get("distance_km", 0),
            a.get("elevation_m", 0),
            sport=a.get("sport", sport),
        )
        for a in week_activities
    )

    return {
        "km": round(sum(a.get("distance_km", 0) for a in week_activities), 1),
        "elevation_m": round(
            sum(a.get("elevation_m", 0) for a in week_activities)
        ),
        "de_km": round(total_de, 1),
        "count": len(week_activities),
    }


def compute_zones(resting_hr: float, max_hr: float) -> dict:
    """Modèle 5 zones — Karvonen (Heart Rate Reserve, %HRR).

    Limites (%HRR): Z1 50-60, Z2 60-70, Z3 70-80, Z4 80-88, Z5 88-100.
    Formule: HR = resting_hr + (max_hr - resting_hr) × %HRR

    Note: les % sont appliqués sur la réserve cardiaque (HRR = HRmax - HRrest),
    pas sur HRmax directement.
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
    """Interprétation ACWR en langage naturel."""
    if acwr is None:
        return "données insuffisantes (< 28 jours)"
    if acwr < 0.8:
        return f"{acwr} — sous-stimulé, augmenter prudemment"
    if acwr <= 1.3:
        return f"{acwr} — sweet spot, continuer comme prévu"
    if acwr <= 1.5:
        return f"{acwr} — risque élevé, réduire 10-20% semaine prochaine"
    return f"{acwr} — RISQUE HAUT, couper 30%+, pas de qualité"
