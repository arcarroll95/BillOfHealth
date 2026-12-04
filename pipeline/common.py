"""Shared helpers for every fetcher.

Rule: fetchers never write bare numbers. Every number goes through `datum()`,
so it always carries its source, data year, confidence and retrieval date.
"""
from __future__ import annotations

import datetime as dt
import json
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "registry"
DATA = ROOT / "data"
USER_AGENT = "BillOfHealth-data-pipeline/0.1 (public-data research project)"
TODAY = dt.date.today().isoformat()


def load_registry(name: str):
    return json.loads((REGISTRY / f"{name}.json").read_text())


def datum(value, unit, source, data_year, confidence="measured", **extra) -> dict:
    d = {
        "value": value,
        "unit": unit,
        "source": source,
        "data_year": data_year,
        "confidence": confidence,
        "retrieved": TODAY,
    }
    d.update({k: v for k, v in extra.items() if v is not None})
    return d


def write_data(rel_path: str, payload: dict) -> Path:
    """Write a data file with a standard envelope."""
    out = DATA / rel_path
    out.parent.mkdir(parents=True, exist_ok=True)
    envelope = {"generated": TODAY, **payload}
    out.write_text(json.dumps(envelope, indent=2, ensure_ascii=False) + "\n")
    return out


_session = requests.Session()
_session.headers["User-Agent"] = USER_AGENT


def get_json(url: str, params: dict | None = None, *, tries: int = 4, pause: float = 0.25):
    """GET with retries and a polite pause between calls."""
    last = None
    for attempt in range(tries):
        try:
            r = _session.get(url, params=params, timeout=60, allow_redirects=False)
            if r.status_code == 200:
                time.sleep(pause)
                return r.json()
            last = RuntimeError(f"HTTP {r.status_code} for {r.url}")
            if r.status_code in (400, 401, 403, 404) or 300 <= r.status_code < 400:
                break  # not worth retrying
        except requests.RequestException as e:
            last = e
        time.sleep(2 ** attempt)
    raise last
