"""Building 3: recruiting clinical trials per condition (ClinicalTrials.gov API v2). No key needed."""
from __future__ import annotations

from ..common import datum, get_json, load_registry, write_data, TODAY

SOURCE = "clinicaltrials-gov"
API = "https://clinicaltrials.gov/api/v2/studies"

SCOPES = {
    "recruiting_worldwide": {},
    "recruiting_us": {"query.locn": "United States"},
    "recruiting_texas": {"query.locn": "Texas"},
    "recruiting_children": {"filter.advanced": "AREA[StdAge]CHILD"},
}


def count(term: str, extra: dict) -> int:
    params = {
        "query.cond": term,
        "filter.overallStatus": "RECRUITING",
        "countTotal": "true",
        "pageSize": 1,
        "fields": "NCTId",
        **extra,
    }
    return get_json(API, params)["totalCount"]


def run() -> list[str]:
    out = {}
    for cond in load_registry("conditions"):
        term = cond["trial_search"]
        out[cond["id"]] = {
            key: datum(
                count(term, extra), "count", SOURCE, TODAY[:4],
                query=f'condition="{term}", status=RECRUITING' + "".join(f", {k}={v}" for k, v in extra.items()),
            )
            for key, extra in SCOPES.items()
        }
    path = write_data("conditions/trials.json", {"source": SOURCE, "items": out})
    return [str(path)]
