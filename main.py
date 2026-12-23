import os
import requests

URL = (
    "https://api.restcountries.com/countries/v5"
    "?response_fields=names.common,capitals,region,population&limit=100"
)


def fetch_data():
    """Fetch country data. Returns a list of raw records, or [] on failure."""
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not api_key:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        return []

    headers = {"Authorization": f"Bearer {api_key}"}

    try:
        response = requests.get(URL, headers=headers)
    except requests.exceptions.RequestException:
        print("Error: Could not reach the server. Check your connection and try again.")
        return []

    if response.status_code != 200:
        print(f"Error: Request failed with status code {response.status_code}.")
        return []

    return response.json()["data"]["objects"]


def process_data(data):
    """Turn raw records into a list of dicts. Does not call the API."""
    countries = []

    for item in data:
        capitals = item.get("capitals") or []
        capital = capitals[0].get("name", "N/A") if capitals else "N/A"

        countries.append(
            {
                "name": item.get("names", {}).get("common", "N/A"),
                "capital": capital,
                "region": item.get("region", "N/A"),
                "population": item.get("population", 0),
            }
        )

    return countries


def main():
    raw = fetch_data()
    countries = process_data(raw)

    print(f"Loaded {len(countries)} countries.")
    for country in countries[:5]:
        print(
            f"{country['name']} - Capital: {country['capital']} | "
            f"Region: {country['region']} | Population: {country['population']:,}"
        )


if __name__ == "__main__":
    main()