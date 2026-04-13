"""GeoMonitor CLI — Phase I entry point."""

import sys
import os

# Add the src directory to the Python path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from usgs_client import fetch_earthquakes


def run():
    """Fetch earthquake data from the USGS and display results."""
    print("GeoMonitor — Earthquake Tracker")
    print("=" * 40)

    # Fetch raw earthquake data from the USGS API
    raw_features = fetch_earthquakes(time_period="day")

    print(f"\nFetched {len(raw_features)} earthquake records from USGS.\n")

    # TODO: Parse each raw feature into a simplified earthquake dict
    #       using parse_earthquake() from earthquake.py

    # TODO: Apply filters (by magnitude, by keyword)
    #       using filter functions from earthquake.py

    # TODO: Display the results using functions from display.py

    # TODO: Handle errors gracefully if the USGS API is unavailable
    #       (currently the app will crash on network failures)

    # For now, show a sample of the raw data so you can see what you're working with
    if raw_features:
        sample = raw_features[0]
        print("Sample raw feature (you'll transform these into something readable):")
        print(f"  ID:        {sample.get('id', 'N/A')}")
        print(f"  Magnitude: {sample['properties'].get('mag', 'N/A')}")
        print(f"  Place:     {sample['properties'].get('place', 'N/A')}")
        print(f"  Time (ms): {sample['properties'].get('time', 'N/A')}")
        print()
        print("Run 'pytest' to see which tests are waiting for you!")


if __name__ == "__main__":
    run()
