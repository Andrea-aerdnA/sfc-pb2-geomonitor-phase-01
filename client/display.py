"""Functions for formatting earthquake data for terminal display."""


def format_earthquake(quake):
    """Format a single earthquake as a human-readable string.

    Args:
        quake: A parsed earthquake dict with keys like magnitude, place, time.

    Returns:
        A formatted string for display in the terminal.
        Example: "M 6.2  |  45km NNE of Hualien City, Taiwan  |  2024-04-03 00:58 UTC"
    """


    magnitude = quake.get("magnitude")
    mag_str = f"{magnitude:.1f}" if isinstance(magnitude, (int, float)) else "N/A"
    place = quake.get("place") or "Unknown location"
    time_str = quake.get("time") or "Unknown time"

    return f"M {mag_str}  |  {place}  |  {time_str}"




def display_earthquakes(quakes):
    """Print a formatted list of earthquakes to the terminal.

    Should include a header with the count of results, then each earthquake
    formatted using format_earthquake(). If the list is empty, print a
    "no results" message instead.

    Args:
        quakes: List of parsed earthquake dicts.
    """

    if not quakes:
        print("No results")
        return

    print(f"Found {len(quakes)} earthquake(s):")
    print("-" * 60)
    for quake in quakes:
        print(format_earthquake(quake))