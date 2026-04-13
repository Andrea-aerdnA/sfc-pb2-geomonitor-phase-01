"""Tests for earthquake parsing and filtering functions.

These tests are FAILING — your job is to implement the functions in
src/earthquake.py to make them pass. Read each test carefully: it tells
you exactly what the function should do.
"""

import pytest
from earthquake import parse_earthquake, filter_by_magnitude, filter_by_keyword


# ---------------------------------------------------------------------------
# Sample USGS GeoJSON features (these are what the real API returns)
# ---------------------------------------------------------------------------

SAMPLE_FEATURE_JAPAN = {
    "type": "Feature",
    "id": "us7000m4wl",
    "properties": {
        "mag": 7.5,
        "place": "18 km SW of Suzu, Japan",
        "time": 1704088209000,
        "url": "https://earthquake.usgs.gov/earthquakes/eventpage/us7000m4wl",
        "detail": "https://earthquake.usgs.gov/fdsnws/event/1/query?eventid=us7000m4wl&format=geojson",
        "felt": 2816,
        "tsunami": 1,
        "alert": "red",
        "type": "earthquake",
        "title": "M 7.5 - 18 km SW of Suzu, Japan",
    },
    "geometry": {
        "type": "Point",
        "coordinates": [136.85, 37.29, 10.0],
    },
}

SAMPLE_FEATURE_CALIFORNIA = {
    "type": "Feature",
    "id": "us6000nh8p",
    "properties": {
        "mag": 4.2,
        "place": "10 km NE of Ridgecrest, California",
        "time": 1706525527000,
        "url": "https://earthquake.usgs.gov/earthquakes/eventpage/us6000nh8p",
        "detail": "https://earthquake.usgs.gov/fdsnws/event/1/query?eventid=us6000nh8p&format=geojson",
        "felt": 85,
        "tsunami": 0,
        "alert": "green",
        "type": "earthquake",
        "title": "M 4.2 - 10 km NE of Ridgecrest, California",
    },
    "geometry": {
        "type": "Point",
        "coordinates": [-117.59, 35.67, 5.3],
    },
}

SAMPLE_FEATURE_ALASKA = {
    "type": "Feature",
    "id": "ak024bexz7n5",
    "properties": {
        "mag": 2.1,
        "place": "45 km N of Anchorage, Alaska",
        "time": 1708028505000,
        "url": "https://earthquake.usgs.gov/earthquakes/eventpage/ak024bexz7n5",
        "detail": "https://earthquake.usgs.gov/fdsnws/event/1/query?eventid=ak024bexz7n5&format=geojson",
        "felt": None,
        "tsunami": 0,
        "alert": None,
        "type": "earthquake",
        "title": "M 2.1 - 45 km N of Anchorage, Alaska",
    },
    "geometry": {
        "type": "Point",
        "coordinates": [-149.90, 61.62, 38.5],
    },
}


# ---------------------------------------------------------------------------
# Tests for parse_earthquake
# ---------------------------------------------------------------------------


class TestParseEarthquake:
    """parse_earthquake should transform a raw GeoJSON feature into a simple dict."""

    def test_extracts_id(self):
        result = parse_earthquake(SAMPLE_FEATURE_JAPAN)
        assert result["id"] == "us7000m4wl"

    def test_extracts_magnitude(self):
        result = parse_earthquake(SAMPLE_FEATURE_JAPAN)
        assert result["magnitude"] == 7.5

    def test_extracts_place(self):
        result = parse_earthquake(SAMPLE_FEATURE_JAPAN)
        assert result["place"] == "18 km SW of Suzu, Japan"

    def test_extracts_time_as_readable_string(self):
        result = parse_earthquake(SAMPLE_FEATURE_JAPAN)
        # The raw time is 1704088209000 (milliseconds since epoch)
        # which is 2024-01-01 07:10:09 UTC
        assert "2024" in result["time"]
        assert isinstance(result["time"], str)

    def test_extracts_longitude(self):
        result = parse_earthquake(SAMPLE_FEATURE_JAPAN)
        assert result["longitude"] == 136.85

    def test_extracts_latitude(self):
        result = parse_earthquake(SAMPLE_FEATURE_JAPAN)
        assert result["latitude"] == 37.29

    def test_extracts_url(self):
        result = parse_earthquake(SAMPLE_FEATURE_JAPAN)
        assert "earthquake.usgs.gov" in result["url"]

    def test_returns_dict_with_all_expected_keys(self):
        result = parse_earthquake(SAMPLE_FEATURE_JAPAN)
        expected_keys = {"id", "magnitude", "place", "time", "longitude", "latitude", "url"}
        assert set(result.keys()) == expected_keys

    def test_works_with_different_feature(self):
        result = parse_earthquake(SAMPLE_FEATURE_CALIFORNIA)
        assert result["id"] == "us6000nh8p"
        assert result["magnitude"] == 4.2
        assert "California" in result["place"]

    def test_handles_feature_with_null_optional_fields(self):
        """Should parse correctly even when felt/alert are None in the raw data."""
        result = parse_earthquake(SAMPLE_FEATURE_ALASKA)
        assert result["id"] == "ak024bexz7n5"
        assert result["magnitude"] == 2.1


# ---------------------------------------------------------------------------
# Tests for filter_by_magnitude
# ---------------------------------------------------------------------------

# Pre-parsed earthquake dicts for filter tests (independent of parse_earthquake)
PARSED_JAPAN = {
    "id": "us7000m4wl",
    "magnitude": 7.5,
    "place": "18 km SW of Suzu, Japan",
    "time": "2024-01-01 07:10 UTC",
    "longitude": 136.85,
    "latitude": 37.29,
    "url": "https://earthquake.usgs.gov/earthquakes/eventpage/us7000m4wl",
}

PARSED_CALIFORNIA = {
    "id": "us6000nh8p",
    "magnitude": 4.2,
    "place": "10 km NE of Ridgecrest, California",
    "time": "2024-01-29 11:52 UTC",
    "longitude": -117.59,
    "latitude": 35.67,
    "url": "https://earthquake.usgs.gov/earthquakes/eventpage/us6000nh8p",
}

PARSED_ALASKA = {
    "id": "ak024bexz7n5",
    "magnitude": 2.1,
    "place": "45 km N of Anchorage, Alaska",
    "time": "2024-02-15 20:11 UTC",
    "longitude": -149.90,
    "latitude": 61.62,
    "url": "https://earthquake.usgs.gov/earthquakes/eventpage/ak024bexz7n5",
}


class TestFilterByMagnitude:
    """filter_by_magnitude should return only quakes at or above the threshold."""

    def setup_method(self):
        self.quakes = [PARSED_JAPAN, PARSED_CALIFORNIA, PARSED_ALASKA]

    def test_filters_above_threshold(self):
        result = filter_by_magnitude(self.quakes, 4.0)
        assert len(result) == 2

    def test_includes_exact_threshold_match(self):
        result = filter_by_magnitude(self.quakes, 4.2)
        assert len(result) == 2

    def test_high_threshold_returns_fewer(self):
        result = filter_by_magnitude(self.quakes, 7.0)
        assert len(result) == 1
        assert result[0]["magnitude"] == 7.5

    def test_low_threshold_returns_all(self):
        result = filter_by_magnitude(self.quakes, 1.0)
        assert len(result) == 3

    def test_very_high_threshold_returns_empty(self):
        result = filter_by_magnitude(self.quakes, 9.0)
        assert len(result) == 0

    def test_returns_new_list(self):
        result = filter_by_magnitude(self.quakes, 1.0)
        assert result is not self.quakes

    def test_empty_input_returns_empty(self):
        result = filter_by_magnitude([], 1.0)
        assert result == []


# ---------------------------------------------------------------------------
# Tests for filter_by_keyword
# ---------------------------------------------------------------------------


class TestFilterByKeyword:
    """filter_by_keyword should return only quakes whose place contains the keyword."""

    def setup_method(self):
        self.quakes = [PARSED_JAPAN, PARSED_CALIFORNIA, PARSED_ALASKA]

    def test_matches_keyword(self):
        result = filter_by_keyword(self.quakes, "Japan")
        assert len(result) == 1

    def test_case_insensitive(self):
        result = filter_by_keyword(self.quakes, "japan")
        assert len(result) == 1

    def test_matches_partial_word(self):
        result = filter_by_keyword(self.quakes, "ridge")
        assert len(result) == 1

    def test_no_match_returns_empty(self):
        result = filter_by_keyword(self.quakes, "Chile")
        assert len(result) == 0

    def test_keyword_in_multiple_places(self):
        result = filter_by_keyword(self.quakes, "km")
        assert len(result) == 3

    def test_empty_input_returns_empty(self):
        result = filter_by_keyword([], "Japan")
        assert result == []
