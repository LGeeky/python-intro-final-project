import os
import requests
import matplotlib

# ------- Phase 1: Core Program -------
matplotlib.use("Agg")   
import matplotlib.pyplot as plt

URL = (
    "https://api.restcountries.com/countries/v5"
    "?response_fields=names.common,capitals,region,population&limit=100"
)


def fetch_data():
    """Fetch all country records, 100 per request. Returns [] on failure."""
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not api_key:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        return []

    headers = {"Authorization": f"Bearer {api_key}"}
    records = []
    offset = 0
    more = True

    while more:
        try:
            response = requests.get(f"{URL}&offset={offset}", headers=headers)
        except requests.exceptions.RequestException:
            print("Error: Could not reach the server. Check your connection and try again.")
            return []

        if response.status_code != 200:
            print(f"Error: Request failed with status code {response.status_code}.")
            return []

        data = response.json()["data"]
        records.extend(data["objects"])
        more = data.get("meta", {}).get("more", False)
        offset += 100

    return records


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
                "population": item.get("population"),
            }
        )

    return countries


# ---------- Phase 2: CLI tool ----------


def search_by_name(countries, term):
    """Case-insensitive partial match on the country name."""
    term = term.strip().lower()
    return [c for c in countries if term in c["name"].lower()]


def filter_by_region(countries, region):
    """Countries in a region (case-insensitive), largest population first."""
    region = region.strip().lower()
    matches = [c for c in countries if c["region"].lower() == region]
    return sorted(matches, key=lambda c: c["population"] or 0, reverse=True)


def find_country(countries, name):
    """Return one country: an exact name match, or a single partial match."""
    name = name.strip().lower()
    for country in countries:
        if country["name"].lower() == name:
            return country

    partial = [c for c in countries if name in c["name"].lower()]
    return partial[0] if len(partial) == 1 else None


def format_country(country):
    population = country["population"]
    population_text = f"{population:,}" if population is not None else "N/A"
    return (
        f"{country['name']} - Capital: {country['capital']} | "
        f"Region: {country['region']} | Population: {population_text}"
    )


def print_results(results, empty_message):
    if not results:
        print(empty_message)
        return
    for country in results:
        print(format_country(country))


def compare_countries(first, second):
    """Return a readable comparison of two countries' populations."""
    if first["population"] is None or second["population"] is None:
        missing = first if first["population"] is None else second
        return f"Population data is not available for {missing['name']}."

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

# ---------- Code for Visualization ----------

def top_by_population(countries, n=10):
    """Return the n most populous countries, largest first."""
    return sorted(countries, key=lambda c: c["population"] or 0, reverse=True)[:n]


def save_population_chart(countries, filename="population_chart.png", n=10):
    """Save a bar chart of the n most populous countries. Returns True if saved."""
    top = top_by_population(
        [c for c in countries if c["population"] is not None], n
    )
    if not top:
        print("No data to chart.")
        return False

    names = [c["name"] for c in top]
    populations = [c["population"] / 1_000_000 for c in top]

    fig, ax = plt.subplots(figsize=(9, 6))
    ax.barh(names, populations, color="steelblue")
    ax.invert_yaxis()  # putting the largest bar at the top
    ax.set_xlabel("Population (millions)")
    ax.set_ylabel("Country")
    ax.set_title(f"Top {len(top)} Most Populous Countries")
    fig.tight_layout()
    fig.savefig(filename, dpi=150)
    plt.close(fig)
    return True


# ---------- Code for Menus ----------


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
    countries = process_data(fetch_data())  

    if not countries:
        print("No country data available. Exiting.")
        return

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Compare two countries")
        print("4. Save population chart (PNG)")
        print("5. Quit")
        choice = ask("Choose an option (1-5): ")

        if choice == "1":
            search_menu(countries)
        elif choice == "2":
            region_menu(countries)
        elif choice == "3":
            compare_menu(countries)
        elif choice == "4":
            if save_population_chart(countries):
                print("Chart saved as population_chart.png")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")


if __name__ == "__main__":
    main()