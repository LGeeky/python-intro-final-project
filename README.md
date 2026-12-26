# Country Explorer

A command-line tool that explores country data from the REST Countries API.

## API being used

[REST Countries](https://restcountries.com), which requires a free API key.
Signed up at restcountries.com/sign-up to get one.

## Installing

```
git clone https://github.com/LGeeky/python-intro-final-project.git
cd python-intro-final-project
python -m venv .venv
source .venv/Scripts/activate   
pip install -r requirements.txt
```

## Setting the API key

The key read from an environment variable but not stored in the code.

- macOS / Linux / Git Bash: `export RESTCOUNTRIES_API_KEY="my_key_here"`
- Windows PowerShell: `$env:RESTCOUNTRIES_API_KEY="my_key_here"`

## Running the program

```
python main.py
```

## Running the tests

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
4. **Save population chart:** creates `population_chart.png` (see Visualization below).
5. **Quit.**

Missing capitals are shown as `N/A`. Empty input, invalid menu choices,
unknown countries, and network or API errors print a message instead of crashing.

## Visualization

[Top 10 most populous countries](population_chart.png)

**What it shows:** A horizontal bar chart of the 10 most populous countries returned by the REST Countries API, with population in millions. It answers the question: *Which countries have the largest populations?* Chose menu option 4 in the CLI to generate `population_chart.png`.

**Main takeaway:** As far as top 10 populous contries: India is the most populous country and Mexico is the least populous country of the top ten.

**Why a bar chart:** A bar chart is the most clear way to compare one number across separate categories. I used horizontal bars for the countries.

## Video Recording

[Watch the project walkthrough](https://www.loom.com/share/b6b407ad28814fc28323c11a2006f811)
