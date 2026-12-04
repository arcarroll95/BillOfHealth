"""Run every fetcher, then the quality checks.

Usage (from the repo root):
    python -m pipeline.run              # all fetchers
    python -m pipeline.run clinicaltrials   # just one
"""
from __future__ import annotations

import sys
import traceback

from .fetchers import census_acs, clinicaltrials
from . import checks

FETCHERS = {
    "clinicaltrials": clinicaltrials,
    "census_acs": census_acs,
}


def main(argv: list[str]) -> int:
    names = argv or list(FETCHERS)
    failed = []
    for name in names:
        print(f"== {name}")
        try:
            for path in FETCHERS[name].run():
                print(f"  wrote {path}")
        except Exception:
            traceback.print_exc()
            failed.append(name)
    code = checks.main([])
    if failed:
        print(f"\nFETCHERS FAILED: {', '.join(failed)}")
        return 1
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
