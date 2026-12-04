"""Building 4: income and poverty by race for every place in the registry (Census ACS 5-year).

Needs a free key in the CENSUS_API_KEY environment variable (GitHub secret).
Finds the newest published ACS 5-year release automatically.
"""
from __future__ import annotations

import datetime as dt
import os

from ..common import datum, get_json, load_registry, write_data

SOURCE = "census-acs5"

# Race/ethnicity suffixes used by Census "iterated" tables.
GROUPS = {
    "all": "",
    "black": "B",          # Black or African American alone
    "white_nh": "H",       # White alone, not Hispanic or Latino
    "hispanic": "I",       # Hispanic or Latino (any race)
    "asian": "D",          # Asian alone
}

# Census uses large negative numbers to mean "not available".
def clean(v):
    try:
        n = float(v)
    except (TypeError, ValueError):
        return None
    return None if n < -1 else n


def geo_params(fips: str) -> dict:
    if fips == "0":
        return {"for": "us:1"}
    if len(fips) == 2:
        return {"for": f"state:{fips}"}
    return {"for": f"county:{fips[2:]}", "in": f"state:{fips[:2]}"}


def latest_year(key: str) -> int:
    for year in range(dt.date.today().year - 1, dt.date.today().year - 5, -1):
        try:
            get_json(f"https://api.census.gov/data/{year}/acs/acs5", {"get": "NAME", "for": "us:1", "key": key}, tries=1)
            return year
        except Exception:
            continue
    raise RuntimeError("No ACS 5-year release found in the last 4 years")


def run() -> list[str]:
    key = os.environ.get("CENSUS_API_KEY")
    if not key:
        print("  skipped: CENSUS_API_KEY not set (get a free key at https://api.census.gov/data/key_signup.html)")
        return []
    year = latest_year(key)
    period = f"{year - 4}-{year}"
    url = f"https://api.census.gov/data/{year}/acs/acs5"

    variables = []
    for sfx in GROUPS.values():
        variables += [f"B19013{sfx}_001E", f"B19013{sfx}_001M", f"B17001{sfx}_001E", f"B17001{sfx}_002E"]

    places = {}
    for place in load_registry("places"):
        rows = get_json(url, {"get": ",".join(variables), **geo_params(place["fips"]), "key": key})
        row = dict(zip(rows[0], rows[1]))
        groups = {}
        for name, sfx in GROUPS.items():
            income = clean(row[f"B19013{sfx}_001E"])
            moe = clean(row[f"B19013{sfx}_001M"])
            total = clean(row[f"B17001{sfx}_001E"])
            below = clean(row[f"B17001{sfx}_002E"])
            poverty = round(100 * below / total, 1) if total and below is not None else None
            groups[name] = {
                "median_household_income": datum(income, "USD/year", SOURCE, period, moe=moe,
                                                 query=f"{year} ACS5 B19013{sfx}_001E"),
                "poverty_rate": datum(poverty, "percent", SOURCE, period,
                                      method=f"B17001{sfx}_002E / B17001{sfx}_001E x 100",
                                      query=f"{year} ACS5 B17001{sfx}"),
            }
        places[place["fips"]] = {"name": place["name"], "groups": groups}

    path = write_data("places/income_poverty.json", {"source": SOURCE, "items": places})
    return [str(path)]
