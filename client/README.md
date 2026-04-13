# GeoMonitor Client — Phase I

A command-line tool that fetches and displays live earthquake data from the USGS.

## Setup

```bash
# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate    # Mac/Linux

# Install dependencies
pip install -r requirements.txt
```

## Running the App

```bash
python main.py
```

## Running Tests

```bash
pytest
```

You should see a mix of passing and failing tests. The passing tests cover
`fetch_earthquakes()` — a function that's already implemented as an example.
The failing tests describe features you need to build.

## Project Structure

```
client/
├── src/
│   ├── usgs_client.py    ← HTTP communication with USGS (implemented)
│   ├── earthquake.py      ← Parsing, filtering, sorting (you implement these)
│   └── display.py         ← Terminal display formatting (you implement these)
├── tests/
│   ├── test_usgs_client.py   ← Passing tests (read these as examples)
│   ├── test_earthquake.py     ← Failing tests (implement features to make them pass)
│   ├── test_display.py        ← Empty (you write tests here)
│   └── test_main.py           ← Failing tests for error handling
├── main.py                ← Entry point (you'll extend this)
├── pyproject.toml         ← Pytest configuration
└── requirements.txt
```
