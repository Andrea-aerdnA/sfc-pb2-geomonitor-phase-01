"""GeoMonitor CLI — Phase I entry point."""

from usgs_client import fetch_earthquakes

import requests
from earthquake import parse_earthquake, filter_by_magnitude, filter_by_keyword
from display import display_earthquakes

def run():
    """Fetch earthquake data from the USGS and display results."""
    print("GeoMonitor — Earthquake Tracker")
    print("=" * 40)

    # Fetch raw earthquake data from the USGS API
    # raw_features = fetch_earthquakes(time_period="day")



    # TODO: Parse each raw feature into a simplified earthquake dict
    #       using parse_earthquake() from earthquake.py

    # TODO: Apply filters (by magnitude, by keyword)
    #       using filter functions from earthquake.py

    # TODO: Display the results using functions from display.py

    # TODO: Handle errors gracefully if the USGS API is unavailable
    #       (currently the app will crash on network failures)

    # For now, show a sample of the raw data so you can see what you're working with

    """ if raw_features:
        sample = raw_features[0]
        print("Sample raw feature (you'll transform these into something readable):")
        print(f"  ID:        {sample.get('id', 'N/A')}")
        print(f"  Magnitude: {sample['properties'].get('mag', 'N/A')}")
        print(f"  Place:     {sample['properties'].get('place', 'N/A')}")
        print(f"  Time (ms): {sample['properties'].get('time', 'N/A')}")
        print()
        print("Run 'pytest' to see which tests are waiting for you!")
    """



    try:
        raw_features = fetch_earthquakes(time_period="day")
    except requests.exceptions.Timeout:
        print("\nError: Request timed out for USGS API. Please try again later.")
        return

    except requests.exceptions.ConnectionError:
        print("\nError: Could not connect to USGS API. Please check network connection.")
        return

    except requests.exceptions.HTTPError as e:
        print(f"\nError: USGS API returned an HTTP error: {e}")
        return

    except requests.exceptions.RequestException as e:
        print(f"\nError: An unexpected error occurred retrieving earthquake data: {e}")
        return


    print(f"\nRetrieved {len(raw_features)} earthquake records from USGS.\n")


    quakes = [parse_earthquake(feature) for feature in raw_features]

    if quakes:
        quake = quakes[0]
        print(f"  ID:        {quake.get('id', 'N/A')}")
        print(f"  Magnitude: {quake.get('magnitude', 'N/A')}")
        print(f"  Place:     {quake.get('place', 'N/A')}")
        print(f"  Time:      {quake.get('time', 'N/A')}")


if __name__ == "__main__":
    run()
