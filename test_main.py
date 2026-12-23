from main import process_data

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
    # fetch_data() returns [] when the request fails
    assert process_data([]) == []