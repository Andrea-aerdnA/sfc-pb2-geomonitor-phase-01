"""Tests for display formatting functions.

This file is intentionally empty — you'll write these tests yourself!

Write tests for:
  - format_earthquake(): Does it return a readable string with the right info?
  - display_earthquakes(): Does it handle empty lists? Non-empty lists?

See test_usgs_client.py for examples of how to structure your tests.
"""


from display import format_earthquake, display_earthquakes


class TestFormatEarthquake:

    def test_formats_complete_earthquake(self):
        quake = {"id": "us001",
            "magnitude": 6.2,
            "place": "45km NNE of Hualien City, Taiwan",
            "time": "2024-04-03 00:58 UTC",}

        result = format_earthquake(quake)

        assert "M 6.2" in result

        assert "45km NNE of Hualien City, Taiwan" in result

        assert "2024-04-03 00:58 UTC" in result

    def test_handles_missing_fields(self):
        quake = {"magnitude": None, "place": None, "time": None}

        result = format_earthquake(quake)

        assert "M N/A" in result

        assert "Unknown location" in result

        assert "Unknown time" in result


class TestDisplayEarthquakes:
    def test_displays_header_and_quakes(self, capsys):
        quakes = [{"id": "us001",
                "magnitude": 6.2,
                "place": "45km NNE of Hualien City, Taiwan",
                "time": "2024-04-03 00:58 UTC",},
                {"id": "us002",
                "magnitude": 4.1,
                "place": "12km S of Tokyo, Japan",
                "time": "2024-04-03 01:15 UTC",},]

        display_earthquakes(quakes)
        captured = capsys.readouterr()

        assert "2" in captured.out

        assert "45km NNE of Hualien City, Taiwan" in captured.out

        assert "12km S of Tokyo, Japan" in captured.out

    def test_displays_message_when_empty(self, capsys):
        display_earthquakes([])
        captured = capsys.readouterr()

        assert "no results" in captured.out.lower()
