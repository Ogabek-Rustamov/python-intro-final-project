# Country Explorer

A command-line tool that downloads data on every country from the REST Countries API and lets you search countries by name or list them by region.

## API

This project uses the [REST Countries](https://restcountries.com) API (`https://api.restcountries.com/countries/v5`).

The API requires a free API key. The program reads it from the `RESTCOUNTRIES_API_KEY` environment variable, so the key is never stored in the code.

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/Ogabek-Rustamov/python-intro-final-project.git
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Get a free API key at [restcountries.com/sign-up](https://restcountries.com/sign-up) and set it:
   ```bash
   export RESTCOUNTRIES_API_KEY="your-key-here"      # macOS/Linux
   # $env:RESTCOUNTRIES_API_KEY="your-key-here"     # Windows PowerShell
   ```

## Usage

```bash
python main.py
```

The program loads all countries from the API and shows a menu. Type a number and press Enter. The menu comes back after each search, until you choose Quit.

## CLI Interactions

- **Search country by name:** type all or part of a name (for example, `ger` finds Algeria, Germany, Niger and Nigeria). Matching countries are shown in a table with capital, region, population and area.
- **Filter countries by region:** type a region (Africa, Americas, Antarctic, Asia, Europe or Oceania) to see all of its countries, sorted by population from largest to smallest. Upper or lower case both work.

If you enter an invalid menu option or a name or region that doesn't match anything, the program shows a message and returns to the menu. If the API key is missing or invalid, or the API can't be reached, the program prints an error message instead of crashing.
