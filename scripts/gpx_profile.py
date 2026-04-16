#!/usr/bin/env python3
"""Parse a GPX file and extract race course profile for coaching.

Usage: python scripts/gpx_profile.py [path/to/file.gpx]

Outputs structured course analysis: distance, elevation stats,
5 km segment breakdown, and major climbs/descents.
"""

from __future__ import annotations

import math
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path

GPX_NS = {"gpx": "http://www.topografix.com/GPX/1/1"}
SEGMENT_KM = 5
MIN_CLIMB_M = 60  # minimum D+ to report a climb
SMOOTHING_WINDOW = 5  # points for elevation smoothing


@dataclass
class Point:
    lat: float
    lon: float
    ele: float
    dist_cum: float = 0.0  # cumulative distance in meters


@dataclass
class Segment:
    start_km: float
    end_km: float
    gain: float
    loss: float
    alt_min: float
    alt_max: float


@dataclass
class Climb:
    start_km: float
    end_km: float
    gain: float
    start_ele: float
    end_ele: float

    @property
    def length_km(self) -> float:
        return self.end_km - self.start_km

    @property
    def gradient_pct(self) -> float:
        length_m = self.length_km * 1000
        return (self.gain / length_m * 100) if length_m > 0 else 0


@dataclass
class CourseProfile:
    name: str
    distance_km: float
    elevation_gain: float
    elevation_loss: float
    alt_min: float
    alt_max: float
    alt_start: float
    alt_finish: float
    segments: list[Segment] = field(default_factory=list)
    climbs: list[Climb] = field(default_factory=list)


def haversine(p1: Point, p2: Point) -> float:
    """Distance in meters between two points."""
    R = 6_371_000
    phi1, phi2 = math.radians(p1.lat), math.radians(p2.lat)
    dphi = math.radians(p2.lat - p1.lat)
    dlam = math.radians(p2.lon - p1.lon)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlam / 2) ** 2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def smooth_elevations(points: list[Point], window: int = SMOOTHING_WINDOW) -> list[float]:
    """Simple moving-average smoothing to reduce GPS elevation noise."""
    raw = [p.ele for p in points]
    n = len(raw)
    if n < window:
        return raw
    half = window // 2
    smoothed = []
    for i in range(n):
        lo = max(0, i - half)
        hi = min(n, i + half + 1)
        smoothed.append(sum(raw[lo:hi]) / (hi - lo))
    return smoothed


def parse_gpx(path: Path) -> list[Point]:
    """Parse GPX file and return list of track points."""
    tree = ET.parse(path)
    root = tree.getroot()
    points = []
    for trkpt in root.findall(".//gpx:trkpt", GPX_NS):
        ele_el = trkpt.find("gpx:ele", GPX_NS)
        if ele_el is None:
            continue
        points.append(
            Point(
                lat=float(trkpt.get("lat")),
                lon=float(trkpt.get("lon")),
                ele=float(ele_el.text),
            )
        )
    return points


def compute_cumulative_distances(points: list[Point]) -> None:
    """Fill dist_cum on each point (in-place)."""
    points[0].dist_cum = 0.0
    for i in range(1, len(points)):
        points[i].dist_cum = points[i - 1].dist_cum + haversine(points[i - 1], points[i])


def build_segments(points: list[Point], elevs: list[float], seg_km: float = SEGMENT_KM) -> list[Segment]:
    """Break the course into fixed-length segments."""
    seg_m = seg_km * 1000
    segments = []
    seg_gain = 0.0
    seg_loss = 0.0
    seg_min = elevs[0]
    seg_max = elevs[0]
    seg_start_km = 0.0
    last_boundary = 0.0

    for i in range(1, len(points)):
        de = elevs[i] - elevs[i - 1]
        if de > 0:
            seg_gain += de
        else:
            seg_loss += abs(de)
        seg_min = min(seg_min, elevs[i])
        seg_max = max(seg_max, elevs[i])

        if points[i].dist_cum - last_boundary >= seg_m:
            segments.append(Segment(
                start_km=round(seg_start_km, 1),
                end_km=round(points[i].dist_cum / 1000, 1),
                gain=round(seg_gain),
                loss=round(seg_loss),
                alt_min=round(seg_min),
                alt_max=round(seg_max),
            ))
            last_boundary = points[i].dist_cum
            seg_start_km = last_boundary / 1000
            seg_gain = seg_loss = 0.0
            seg_min = seg_max = elevs[i]

    # Last partial segment
    if points[-1].dist_cum - last_boundary > 100:
        segments.append(Segment(
            start_km=round(seg_start_km, 1),
            end_km=round(points[-1].dist_cum / 1000, 1),
            gain=round(seg_gain),
            loss=round(seg_loss),
            alt_min=round(seg_min),
            alt_max=round(seg_max),
        ))

    return segments


def find_climbs(points: list[Point], elevs: list[float], min_gain: float = MIN_CLIMB_M) -> list[Climb]:
    """Identify major climbs using a threshold-based approach.

    A climb starts when elevation rises and ends when it drops by more
    than 30m from the local peak. Only climbs with >= min_gain are kept.
    """
    climbs = []
    i = 0
    n = len(points)

    while i < n - 1:
        # Find start of a climb
        while i < n - 1 and elevs[i + 1] <= elevs[i]:
            i += 1
        if i >= n - 1:
            break

        climb_start_idx = i
        peak_ele = elevs[i]
        peak_idx = i

        # Follow the climb, tolerating small dips
        j = i + 1
        while j < n:
            if elevs[j] > peak_ele:
                peak_ele = elevs[j]
                peak_idx = j
            # End climb if we've dropped 30m from peak
            if peak_ele - elevs[j] > 30:
                break
            j += 1

        total_gain = peak_ele - elevs[climb_start_idx]
        if total_gain >= min_gain:
            climbs.append(Climb(
                start_km=round(points[climb_start_idx].dist_cum / 1000, 1),
                end_km=round(points[peak_idx].dist_cum / 1000, 1),
                gain=round(total_gain),
                start_ele=round(elevs[climb_start_idx]),
                end_ele=round(peak_ele),
            ))

        i = peak_idx + 1

    return climbs


def analyze_gpx(path: Path) -> CourseProfile:
    """Full course analysis from a GPX file."""
    points = parse_gpx(path)
    if len(points) < 2:
        raise ValueError(f"GPX file has too few points ({len(points)})")

    compute_cumulative_distances(points)
    elevs = smooth_elevations(points)

    total_gain = sum(max(0, elevs[i] - elevs[i - 1]) for i in range(1, len(points)))
    total_loss = sum(max(0, elevs[i - 1] - elevs[i]) for i in range(1, len(points)))

    # Extract name from GPX
    tree = ET.parse(path)
    root = tree.getroot()
    name_el = root.find(".//gpx:trk/gpx:name", GPX_NS)
    if name_el is None:
        name_el = root.find(".//gpx:metadata/gpx:name", GPX_NS)
    name = name_el.text.strip() if name_el is not None else path.stem

    return CourseProfile(
        name=name,
        distance_km=round(points[-1].dist_cum / 1000, 1),
        elevation_gain=round(total_gain),
        elevation_loss=round(total_loss),
        alt_min=round(min(elevs)),
        alt_max=round(max(elevs)),
        alt_start=round(elevs[0]),
        alt_finish=round(elevs[-1]),
        segments=build_segments(points, elevs),
        climbs=find_climbs(points, elevs),
    )


def format_profile(profile: CourseProfile) -> str:
    """Format course profile as readable text."""
    lines = [
        f"# {profile.name}",
        "",
        f"Distance : {profile.distance_km} km",
        f"D+ : {profile.elevation_gain} m | D- : {profile.elevation_loss} m",
        f"Altitude : {profile.alt_min}–{profile.alt_max} m (départ {profile.alt_start} m, arrivée {profile.alt_finish} m)",
        "",
        "## Segments",
        "",
        "| Segment | D+ | D- | Alt min–max |",
        "|---------|----|----|-------------|",
    ]
    for s in profile.segments:
        lines.append(f"| km {s.start_km}–{s.end_km} | {s.gain} m | {s.loss} m | {s.alt_min}–{s.alt_max} m |")

    if profile.climbs:
        lines += [
            "",
            "## Montées principales",
            "",
            "| Position | D+ | Longueur | Pente moy. | Altitude |",
            "|----------|----|----------|------------|----------|",
        ]
        for c in profile.climbs:
            lines.append(
                f"| km {c.start_km}–{c.end_km} | {c.gain} m | {c.length_km:.1f} km | {c.gradient_pct:.1f}% | {c.start_ele}→{c.end_ele} m |"
            )

    return "\n".join(lines)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        # Default: look for a .gpx file in project root
        root = Path(__file__).parent.parent
        gpx_files = list(root.glob("*.gpx"))
        if not gpx_files:
            print("Usage: python scripts/gpx_profile.py <file.gpx>")
            sys.exit(1)
        gpx_path = gpx_files[0]
    else:
        gpx_path = Path(sys.argv[1])

    if not gpx_path.exists():
        print(f"Error: {gpx_path} not found")
        sys.exit(1)

    print(f"Parsing {gpx_path.name}...")
    profile = analyze_gpx(gpx_path)
    print(format_profile(profile))
