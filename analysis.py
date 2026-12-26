"""Functions shared by the notebook and the tests."""
import pandas as pd

SOURCES = ["hydro", "solar", "wind", "other_renewable", "nuclear", "fossil"]
LAST_FULL_YEAR = 2024   # 2025 covers only 13 of the 19 countries


def load(path="data/electricity_latin_america.csv"):
    return pd.read_csv(path)


def check(data):
    """Return the facts that decide how the data can be used."""
    total = data[[f"{s}_electricity" for s in SOURCES]].sum(axis=1)
    return {
        "rows": len(data),
        "duplicates": int(data.duplicated(["country", "year"]).sum()),
        "missing": data.isna().sum()[lambda x: x > 0].to_dict(),
        "largest_gap_twh": float((total - data["electricity_generation"]).abs().max()),
        "countries_per_year": data.groupby("year")["country"].nunique(),
    }


def regional_mix(data):
    """Percent of regional generation by source, complete years only."""
    full = data[data["year"] <= LAST_FULL_YEAR]
    total = full.groupby("year")[[f"{s}_electricity" for s in SOURCES]].sum()
    total.columns = SOURCES
    return total.div(total.sum(axis=1), axis=0) * 100


def add_shares(data):
    data = data.copy()
    for source in SOURCES:
        data[f"{source}_share"] = data[f"{source}_electricity"].fillna(0) / data["electricity_generation"] * 100
    data["wind_solar_share"] = data["wind_share"] + data["solar_share"]
    return data


def yearly_changes(data):
    """Change in TWh against the previous year, as a percent of that year's generation.

    Shares always add up to 100, so comparing changes in shares would create a
    negative link by itself. Changes in TWh avoid that.
    """
    data = data.sort_values(["country", "year"]).copy()
    groups = data.groupby("country")
    base = groups["electricity_generation"].shift()
    for source in ("hydro", "fossil"):
        data[f"{source}_change"] = groups[f"{source}_electricity"].diff() / base * 100
    return data.dropna(subset=["hydro_change", "fossil_change"])


def hydro_risk(data):
    """Per country: hydro share, how much it swings, and the link with fossil output."""
    shares = add_shares(data).sort_values(["country", "year"])
    changes = yearly_changes(data)
    link = {c: x["hydro_change"].corr(x["fossil_change"]) for c, x in changes.groupby("country")}
    out = shares.groupby("country").agg(mean_hydro_share=("hydro_share", "mean"),
                                        swing=("hydro_share", lambda x: x.diff().std()))
    out["hydro_fossil_corr"] = pd.Series(link)
    return out
