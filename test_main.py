from main import (
    process_data,
    search_by_name,
    filter_by_region,
    compare_countries,
    top_by_population,
    save_population_chart,
)

# Records copied from a real response
COMPLETE_RECORD = {
    "names": {"common": "Albania"},
    "capitals": [{"name": "Tirana"}],
    "region": "Europe",
    "population": 2335930,
}

MISSING_CAPITAL_RECORD = {
    "names": {"common": "Andorra"},
    "region": "Europe",
    "population": 89752,
}


def test_complete_record_has_every_field():
    result = process_data([COMPLETE_RECORD])

    assert result == [
        {
            "name": "Albania",
            "capital": "Tirana",
            "region": "Europe",
            "population": 2335930,
        }
    ]

def test_missing_capital_uses_fallback():
    result = process_data([MISSING_CAPITAL_RECORD])

    assert result[0]["name"] == "Andorra"
    assert result[0]["capital"] == "N/A"


def test_empty_data_returns_empty_list():
    assert process_data([]) == []

SAMPLE = [
    {"name": "Finland", "capital": "Helsinki", "region": "Europe", "population": 5530719},
    {"name": "Iceland", "capital": "Reykjavik", "region": "Europe", "population": 366425},
    {"name": "Kenya", "capital": "Nairobi", "region": "Africa", "population": 53000000},
]


def test_search_is_case_insensitive_and_partial():
    names = [c["name"] for c in search_by_name(SAMPLE, "LAND")]
    assert names == ["Finland", "Iceland"]


def test_filter_by_region_sorts_by_population():
    names = [c["name"] for c in filter_by_region(SAMPLE, "europe")]
    assert names == ["Finland", "Iceland"]


def test_compare_countries_reports_larger():
    message = compare_countries(SAMPLE[0], SAMPLE[1])
    assert "Finland" in message
    assert "more people" in message

def test_top_by_population_returns_largest_first():
    names = [c["name"] for c in top_by_population(SAMPLE, 2)]
    assert names == ["Kenya", "Finland"]

def test_save_population_chart_creates_png(tmp_path):
    output = tmp_path / "chart.png"

    saved = save_population_chart(SAMPLE, filename=str(output), n=3)

    assert saved is True
    assert output.exists()
    assert output.stat().st_size > 0

def test_save_population_chart_with_no_data_returns_false(tmp_path):
    output = tmp_path / "chart.png"

    saved = save_population_chart([], filename=str(output))

    assert saved is False
    assert not output.exists()

def test_missing_population_stays_none():
    record = {"names": {"common": "Nowhere"}, "region": "Europe"}
    assert process_data([record])[0]["population"] is None


def test_compare_with_missing_population_does_not_crash():
    first = {"name": "A", "capital": "X", "region": "Europe", "population": None}
    second = {"name": "B", "capital": "Y", "region": "Europe", "population": 100}
    assert "not available" in compare_countries(first, second)