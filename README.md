# Country Explorer

A command-line tool that explores country data from the REST Countries API.

## API used

[REST Countries](https://restcountries.com), which requires a free API key.
Sign up at restcountries.com/sign-up to get one.

## Install

```
git clone https://github.com/LGeeky/python-intro-final-project.git
cd python-intro-final-project
python -m venv .venv
source .venv/Scripts/activate   # Windows Git Bash; on macOS/Linux use .venv/bin/activate
pip install -r requirements.txt
```

## Set your API key

The key is read from an environment variable and is never stored in the code.

- macOS / Linux / Git Bash: `export RESTCOUNTRIES_API_KEY="your_key_here"`
- Windows PowerShell: `$env:RESTCOUNTRIES_API_KEY="your_key_here"`

## Run the program

```
python main.py
```

## Run the tests

```
pytest
```

The tests cover the parsing function and the search, filter, and compare
helpers. They use sample data and do not call the API.

## CLI features

The program fetches the data once at startup, then shows a menu:

1. **Search by name:** case-insensitive partial match (for example, `land` finds Finland and Iceland).
2. **Filter by region:** lists every country in a region (Africa, Asia, Europe, Oceania, and so on), largest population first.
3. **Compare two countries:** shows which has the larger population and by how much.
4. **Quit.**

Missing capitals are shown as `N/A`. Empty input, invalid menu choices,
unknown countries, and network or API errors print a message instead of crashing.
