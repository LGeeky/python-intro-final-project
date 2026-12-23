# Core Program for fetching and processing country data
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


# CLI tool 


def search_by_name(countries, term):
    """Case-insensitive partial match on the country name."""
    term = term.strip().lower()
    return [c for c in countries if term in c["name"].lower()]


def filter_by_region(countries, region):
    """Countries in a region (case-insensitive), largest population first."""
    region = region.strip().lower()
    matches = [c for c in countries if c["region"].lower() == region]
    return sorted(matches, key=lambda c: c["population"], reverse=True)


def find_country(countries, name):
    """Return one country: an exact name match, or a single partial match."""
    name = name.strip().lower()
    for country in countries:
        if country["name"].lower() == name:
            return country

    partial = [c for c in countries if name in c["name"].lower()]
    return partial[0] if len(partial) == 1 else None


def format_country(country):
    return (
        f"{country['name']} - Capital: {country['capital']} | "
        f"Region: {country['region']} | Population: {country['population']:,}"
    )


def print_results(results, empty_message):
    if not results:
        print(empty_message)
        return
    for country in results:
        print(format_country(country))


def compare_countries(first, second):
    """Return a readable comparison of two countries' populations."""
    if first["population"] == second["population"]:
        return f"{first['name']} and {second['name']} have the same population."

    bigger, smaller = (
        (first, second) if first["population"] > second["population"] else (second, first)
    )
    difference = bigger["population"] - smaller["population"]
    return (
        f"{bigger['name']} ({bigger['population']:,}) has {difference:,} more people "
        f"than {smaller['name']} ({smaller['population']:,})."
    )


def ask(prompt):
    """input() that returns '' instead of crashing if input ends."""
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return ""


def search_menu(countries):
    term = ask("Search: ")
    if not term:
        print("Please enter a search term.")
        return
    results = search_by_name(countries, term)
    print_results(results, f"No countries found matching '{term}'.")


def region_menu(countries):
    region = ask("Region (e.g. Africa, Asia, Europe, Oceania): ")
    if not region:
        print("Please enter a region.")
        return
    results = filter_by_region(countries, region)
    print_results(results, f"No countries found in region '{region}'.")


def compare_menu(countries):
    first = find_country(countries, ask("First country: "))
    second = find_country(countries, ask("Second country: "))

    if first is None or second is None:
        print("Could not find both countries. Try the full country name.")
        return

    print(compare_countries(first, second))


def main():
    countries = process_data(fetch_data())  # fetched once, before the menu loop

    if not countries:
        print("No country data available. Exiting.")
        return

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Compare two countries")
        print("4. Quit")
        choice = ask("Choose an option (1-4): ")

        if choice == "1":
            search_menu(countries)
        elif choice == "2":
            region_menu(countries)
        elif choice == "3":
            compare_menu(countries)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()