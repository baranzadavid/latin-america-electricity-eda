# Is Latin America still a hydro region?

Exploratory analysis of electricity generation in 19 countries, 2000 to 2025, with Python and pandas.

**[Open the notebook](analysis.ipynb)** to see the full analysis with its charts.

![Electricity mix in Latin America](docs/regional_mix.png)

## Findings

1. Hydro fell from 61% of generation in 2000 to 42% in 2024.
2. Wind and solar rose from almost zero to 17%, but unevenly: 43% in Uruguay and 4% in Colombia.
3. When hydro falls, fossil generation tends to rise. In Colombia the correlation is −0.79.

![Hydro and fossil generation in Colombia](docs/colombia.png)

## Two traps avoided

- **An incomplete year.** Only 13 of the 19 countries have 2025 data. Regional totals stop in 2024.
- **A misleading correlation.** Hydro and fossil *shares* correlate at −0.92, partly because shares must add up to 100. Measured in energy, the link is −0.57.

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows. On macOS or Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook analysis.ipynb
python -m pytest
```

`python prepare_data.py` downloads the latest version of the data. New figures may change the results.

## Data and limitations

Data: [Our World in Data, energy dataset](https://github.com/owid/energy-data), CC BY 4.0. It draws on Ember and the Energy Institute, among other sources.

- Correlation does not prove that drought caused each change. Rainfall data would be the next step.
- Yearly figures hide dry seasons inside a year.

Developed with AI assistance.
