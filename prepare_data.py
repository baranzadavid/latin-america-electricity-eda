"""Download the Our World in Data energy file and keep the columns this study uses."""
from pathlib import Path

import pandas as pd

URL = "https://raw.githubusercontent.com/owid/energy-data/master/owid-energy-data.csv"
COUNTRIES = [
    "Argentina", "Bolivia", "Brazil", "Chile", "Colombia", "Costa Rica", "Cuba",
    "Dominican Republic", "Ecuador", "El Salvador", "Guatemala", "Honduras", "Mexico",
    "Nicaragua", "Panama", "Paraguay", "Peru", "Uruguay", "Venezuela",
]
SOURCES = ["hydro", "solar", "wind", "other_renewable", "nuclear", "fossil"]


def select(raw):
    columns = ["country", "iso_code", "year", "population", "electricity_generation",
               "carbon_intensity_elec"] + [f"{s}_electricity" for s in SOURCES]
    keep = raw["country"].isin(COUNTRIES) & raw["year"].between(2000, 2025)
    return raw.loc[keep, columns].sort_values(["country", "year"]).reset_index(drop=True)


if __name__ == "__main__":
    data = select(pd.read_csv(URL))
    path = Path(__file__).parent / "data" / "electricity_latin_america.csv"
    data.to_csv(path, index=False)
    print(f"Saved {len(data)} rows to {path.name}")
