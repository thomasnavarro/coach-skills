"""Tests for pure/file-IO functions in race_details.py.

Network-dependent functions (load_garmin, load_strava, fetch_*) are excluded.
"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

from race_details import (
    _f_to_c,
    _segment_metrics,
    _stream,
    build_summary_md,
    hr_to_zone,
    load_zones,
    per_km_from_strava_streams,
)

ZONES = {"z1": [128, 142], "z2": [142, 156], "z3": [156, 170], "z4": [170, 181], "z5": [181, 200]}


# ---------------------------------------------------------------------------
# _f_to_c
# ---------------------------------------------------------------------------

class TestFToC:
    def test_freezing_point(self):
        assert _f_to_c(32) == 0.0

    def test_body_temp(self):
        assert _f_to_c(98.6) == 37.0

    def test_celsius_equivalent(self):
        assert _f_to_c(68) == 20.0

    def test_none_returns_none(self):
        assert _f_to_c(None) is None

    def test_string_returns_none(self):
        assert _f_to_c("hot") is None

    def test_negative(self):
        assert _f_to_c(-40) == -40.0  # -40°F == -40°C


# ---------------------------------------------------------------------------
# hr_to_zone
# ---------------------------------------------------------------------------

class TestHrToZone:
    def test_none_returns_question_mark(self):
        assert hr_to_zone(None, ZONES) == "?"

    def test_below_z1_min_returns_z1(self):
        assert hr_to_zone(100, ZONES) == "z1"

    def test_z1_lower_boundary(self):
        assert hr_to_zone(128, ZONES) == "z1"

    def test_z1_upper_boundary(self):
        assert hr_to_zone(141, ZONES) == "z1"

    def test_z2_lower_boundary(self):
        assert hr_to_zone(142, ZONES) == "z2"

    def test_z3(self):
        assert hr_to_zone(160, ZONES) == "z3"

    def test_z4(self):
        assert hr_to_zone(175, ZONES) == "z4"

    def test_z5_at_z4_upper(self):
        assert hr_to_zone(181, ZONES) == "z5"

    def test_z5_above_all_zones(self):
        assert hr_to_zone(200, ZONES) == "z5"


# ---------------------------------------------------------------------------
# load_zones
# ---------------------------------------------------------------------------

class TestLoadZones:
    def test_missing_file_returns_fallback(self, tmp_path, monkeypatch):
        import race_details
        monkeypatch.setattr(race_details, "CONTEXT_PATH", tmp_path / "nonexistent.yaml")
        zones = load_zones()
        assert "z1" in zones and "z5" in zones
        assert len(zones) == 5

    def test_file_with_zones_returns_them(self, tmp_path, monkeypatch):
        import race_details
        ctx = tmp_path / "ctx.yaml"
        ctx.write_text("zones:\n  z1: [130, 145]\n  z2: [145, 158]\n  z3: [158, 172]\n  z4: [172, 182]\n  z5: [182, 200]\n")
        monkeypatch.setattr(race_details, "CONTEXT_PATH", ctx)
        zones = load_zones()
        assert zones["z1"] == [130, 145]

    def test_file_without_zones_key_returns_fallback(self, tmp_path, monkeypatch):
        """Regression: load_zones used to return {} when key missing → KeyError in hr_to_zone."""
        import race_details
        ctx = tmp_path / "ctx.yaml"
        ctx.write_text("athlete:\n  name: Thomas\n")
        monkeypatch.setattr(race_details, "CONTEXT_PATH", ctx)
        zones = load_zones()
        assert "z1" in zones  # must not return empty dict

    def test_empty_yaml_returns_fallback(self, tmp_path, monkeypatch):
        import race_details
        ctx = tmp_path / "ctx.yaml"
        ctx.write_text("")
        monkeypatch.setattr(race_details, "CONTEXT_PATH", ctx)
        zones = load_zones()
        assert "z1" in zones


# ---------------------------------------------------------------------------
# _stream helper
# ---------------------------------------------------------------------------

class TestStream:
    def test_existing_key(self):
        streams = {"heartrate": {"data": [140, 150, 160]}}
        assert _stream(streams, "heartrate") == [140, 150, 160]

    def test_missing_key_returns_empty(self):
        assert _stream({}, "heartrate") == []

    def test_key_without_data_returns_empty(self):
        assert _stream({"heartrate": {}}, "heartrate") == []


# ---------------------------------------------------------------------------
# _segment_metrics
# ---------------------------------------------------------------------------

class TestSegmentMetrics:
    def test_empty_inputs(self):
        result = _segment_metrics([], [], [], [], ZONES)
        assert result["hr_avg"] is None
        assert result["zone_dominant"] is None
        assert result["elev_gain"] == 0
        assert result["elev_loss"] == 0

    def test_hr_zone_counting(self):
        # All samples in z2 [142, 156]
        seg_hr = [145, 148, 150]
        result = _segment_metrics(seg_hr, [], [], [], ZONES)
        assert result["zone_count"]["z2"] == 3
        assert result["zone_dominant"] == "z2"

    def test_hr_stats(self):
        seg_hr = [140, 150, 160]
        result = _segment_metrics(seg_hr, [], [], [], ZONES)
        assert result["hr_avg"] == pytest.approx(150.0, 0.1)
        assert result["hr_max"] == 160
        assert result["hr_min"] == 140

    def test_elev_gain_loss(self):
        # 100m up, 50m down, 20m up
        seg_alt = [0, 100, 50, 70]
        result = _segment_metrics([], seg_alt, [], [], ZONES)
        assert result["elev_gain"] == pytest.approx(120.0)
        assert result["elev_loss"] == pytest.approx(50.0)

    def test_flat_terrain_no_gain_loss(self):
        seg_alt = [200, 200, 200]
        result = _segment_metrics([], seg_alt, [], [], ZONES)
        assert result["elev_gain"] == 0
        assert result["elev_loss"] == 0

    def test_cadence_avg(self):
        result = _segment_metrics([], [], [], [170, 180, 190], ZONES)
        assert result["cadence_avg"] == pytest.approx(180.0)


# ---------------------------------------------------------------------------
# per_km_from_strava_streams
# ---------------------------------------------------------------------------

def _make_streams(dist_m: list[float], time_s: list[int], hr: list[int] | None = None) -> dict:
    streams = {
        "distance": {"data": dist_m},
        "time": {"data": time_s},
    }
    if hr is not None:
        streams["heartrate"] = {"data": hr}
    return streams


class TestPerKmFromStravaStreams:
    def test_empty_streams_returns_empty(self):
        assert per_km_from_strava_streams({}, ZONES) == []

    def test_no_dist_data_returns_empty(self):
        streams = {"time": {"data": [0, 60, 120]}}
        assert per_km_from_strava_streams(streams, ZONES) == []

    def test_single_km_row(self):
        # 1000m in 300s = 5:00/km: 101 samples at 10m/3s each
        dist = list(range(0, 1001, 10))   # 0, 10, 20, ..., 1000
        time = list(range(0, 301, 3))     # 0, 3, 6, ..., 300
        rows = per_km_from_strava_streams(_make_streams(dist, time), ZONES)
        assert len(rows) >= 1
        first = rows[0]
        assert first["km"] == 1
        assert first["pace_min_km"] == "5:00"

    def test_no_hr_data_hr_avg_is_none(self):
        dist = list(range(0, 1001, 10))
        time = list(range(0, 3010, 30))
        rows = per_km_from_strava_streams(_make_streams(dist, time), ZONES)
        assert rows[0]["hr_avg"] is None

    def test_two_km_rows(self):
        dist = list(range(0, 2001, 10))
        time = list(range(0, len(dist) * 30, 30))
        rows = per_km_from_strava_streams(_make_streams(dist, time), ZONES)
        assert len(rows) >= 2
        assert rows[0]["km"] == 1
        assert rows[1]["km"] == 2

    def test_zone_distribution_sums_to_100(self):
        dist = list(range(0, 1001, 10))
        time = list(range(0, 3010, 30))
        hr = [150] * len(dist)  # all z2
        rows = per_km_from_strava_streams(_make_streams(dist, time, hr), ZONES)
        total = sum(rows[0]["zone_distribution_pct"].values())
        assert total == pytest.approx(100.0, abs=1.0)


# ---------------------------------------------------------------------------
# build_summary_md
# ---------------------------------------------------------------------------

class TestBuildSummaryMd:
    ACTIVITY = {
        "activityName": "Besançon Trail",
        "distance": 21000,
        "duration": 7200,
        "elevationGain": 650,
        "elevationLoss": 650,
        "averageHR": 162,
        "maxHR": 181,
        "averageRunningCadenceInStepsPerMinute": 174,
    }

    def test_title_in_output(self):
        markdown = build_summary_md(self.ACTIVITY, None, [], None)
        assert "Besançon Trail" in markdown

    def test_distance_in_output(self):
        markdown = build_summary_md(self.ACTIVITY, None, [], None)
        assert "21.00 km" in markdown

    def test_weather_section_absent_when_none(self):
        markdown = build_summary_md(self.ACTIVITY, None, [], None)
        assert "Météo" not in markdown

    def test_weather_in_celsius(self):
        weather = {"temp": 68, "apparentTemp": 65, "relativeHumidity": 70, "windSpeed": 3}
        markdown = build_summary_md(self.ACTIVITY, weather, [], None)
        assert "20.0°C" in markdown  # 68°F converted

    def test_splits_table_present_when_rows(self):
        dist = list(range(0, 1001, 10))
        time = list(range(0, 3010, 30))
        rows = per_km_from_strava_streams(_make_streams(dist, time), ZONES)
        markdown = build_summary_md(self.ACTIVITY, None, rows, None)
        assert "Splits par KM" in markdown
        assert "Statistiques rapides" in markdown
