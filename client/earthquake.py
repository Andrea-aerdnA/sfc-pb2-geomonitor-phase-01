"""Pure functions for parsing, filtering, and sorting earthquake data."""

from datetime import datetime, timezone

def parse_earthquake(feature):
    """Convert a raw USGS GeoJSON feature into a simplified earthquake dict.

    The USGS API returns deeply nested GeoJSON. This function extracts the
    fields we care about into a flat, easy-to-use dictionary.

    Args:
        feature: A single GeoJSON feature dict from the USGS API response.
                 Has keys "id", "properties" (dict), and "geometry" (dict).

    Returns:
        A dict with keys:
            - id (str): The USGS event ID
            - magnitude (float): The earthquake magnitude
            - place (str): Human-readable location description
            - time (str): Human-readable UTC time string
            - longitude (float): Longitude of the epicenter
            - latitude (float): Latitude of the epicenter
            - url (str): Link to the USGS event page
    """


    properties = feature.get("properties", {})
    coordinates = feature.get("geometry", {}).get("coordinates", [None, None, None])

    raw_time_ms = properties.get("time")
    time_str = ""
    if raw_time_ms is not None:
        dt = datetime.fromtimestamp(raw_time_ms / 1000.0, tz=timezone.utc)
        time_str = dt.strftime("%Y-%m-%d %H:%M:%S UTC")

    return {"id": feature.get("id"),
        "magnitude": properties.get("mag"),
        "place": properties.get("place"),
        "time": time_str,
        "longitude": coordinates[0],
        "latitude": coordinates[1],
        "url": properties.get("url"),}


def filter_by_magnitude(quakes, min_mag):
    """Filter earthquakes by minimum magnitude.

    Args:
        quakes: List of parsed earthquake dicts.
        min_mag: Minimum magnitude threshold (inclusive).

    Returns:
        A new list containing only earthquakes with magnitude >= min_mag.
    """


    return [q for q in quakes
        if q.get("magnitude") is not None and q["magnitude"] >= min_mag]



def filter_by_keyword(quakes, keyword):
    """Filter earthquakes by a keyword in the place name.

    Args:
        quakes: List of parsed earthquake dicts.
        keyword: Search string to match against the 'place' field.
                 Matching is case-insensitive.

    Returns:
        A new list containing only earthquakes whose place contains the keyword.
    """

    search_term = keyword.lower()
    return [q for q in quakes
        if q.get("place") and search_term in q["place"].lower()]
