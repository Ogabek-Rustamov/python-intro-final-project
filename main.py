import os

import requests

API_URL = "https://api.restcountries.com/countries/v5"
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")
FIELDS = "names.common,capitals,region,subregion,population,area"


def fetch_data(limit=100):
    """Fetch all countries from the API. Returns a list of raw records, or an empty list on failure."""
    if not API_KEY:
        print("Error: no API key found. Set the RESTCOUNTRIES_API_KEY environment variable.")
        return []

    headers = {"Authorization": f"Bearer {API_KEY}"}
    records = []
    offset = 0

    try:
        while True:
            params = {"response_fields": FIELDS, "limit": limit, "offset": offset}
            response = requests.get(API_URL, headers=headers, params=params, timeout=15)
            response.raise_for_status()

            data = response.json().get("data", {})
            objects = data.get("objects", [])
            records.extend(objects)

            if not data.get("meta", {}).get("more") or not objects:
                return records
            offset += len(objects)
    except requests.exceptions.HTTPError as e:
        print(f"Error: the API returned a bad status code ({e.response.status_code}).")
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
    except ValueError:
        print("Error: the API response was not valid JSON.")
    return []


def process_data(data):
    """Extract the fields we need. Returns a list of country dictionaries."""
    countries = []
    for item in data:
        capitals = item.get("capitals") or []
        countries.append({
            "name": (item.get("names") or {}).get("common", "Unknown"),
            "capital": capitals[0].get("name", "N/A") if capitals else "N/A",
            "region": item.get("region") or "Unknown",
            "subregion": item.get("subregion") or "Unknown",
            "population": item.get("population") or 0,
            "area": (item.get("area") or {}).get("kilometers") or 0,
        })
    return countries


def display_results(results):
    """Print results to the terminal in a readable format."""
    pass


def main():
    data = fetch_data()
    if not data:
        return

    records = process_data(data)
    display_results(records)


if __name__ == "__main__":
    main()
