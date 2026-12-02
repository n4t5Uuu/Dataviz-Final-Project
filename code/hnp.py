"""Shared helpers for the SDG 3 analysis notebooks."""
from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "hnp_clean.csv"

# World Bank indicator code -> short column name used in the notebooks
INDICATORS = {
    "SP.DYN.LE00.IN": "LE",      # life expectancy at birth (years)
    "SP.DYN.IMRT.IN": "IMR",     # infant mortality (per 1,000 live births)
    "SH.DYN.MORT": "U5MR",       # under-five mortality (per 1,000)
    "SH.STA.MMRT": "MMR",        # maternal mortality ratio (per 100,000 live births)
    "SH.XPD.PCAP": "HEXP",       # health expenditure per capita (current US$)
    "SH.IMM.MEAS": "MCV",        # measles immunization (% of children 12-23 months)
    "SP.POP.TOTL": "POP",        # population, total
}
ORDER = ["LE", "IMR", "U5MR", "MMR", "HEXP", "MCV", "POP"]


def load_long(path=DATA_PATH):
    """Read the cleaned long-format file (one row per country, indicator, year)."""
    return pd.read_csv(path, encoding="utf-8-sig")


def to_wide(long):
    """One row per country-year, one column per indicator."""
    wide = long.pivot_table(
        index=["Country Name", "Year"],
        columns="Indicator Code",
        values="Value",
        aggfunc="first",
    )
    return wide.rename(columns=INDICATORS).reset_index()


def load_wide(path=DATA_PATH):
    return to_wide(load_long(path))


def paired(wide, indicator, start_year, end_year):
    """Countries that report `indicator` in both years, as columns start/end."""
    pick = lambda year: wide[wide.Year == year].set_index("Country Name")[indicator]
    return pd.concat([pick(start_year), pick(end_year)], axis=1, keys=["start", "end"]).dropna()
