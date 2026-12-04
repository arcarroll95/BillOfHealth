"""Quality checks. Run on every refresh and every pull request.

Exit codes:
  0 = all good
  1 = broken (invalid registry or data): never publish
  2 = valid but needs a human look (big swings, numbers that disappeared)
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

from .common import DATA, REGISTRY, ROOT

SCHEMAS = ROOT / "schemas"
SWING = 0.5  # flag changes bigger than 50% since the last published version


def validator(name: str) -> Draft202012Validator:
    return Draft202012Validator(json.loads((SCHEMAS / f"{name}.schema.json").read_text()), format_checker=FormatChecker())


def walk_datums(obj, path=""):
    """Yield (path, datum) for every datum-shaped object in a data file."""
    if isinstance(obj, dict):
        if "confidence" in obj and "source" in obj and "value" in obj:
            yield path, obj
            return
        for k, v in obj.items():
            yield from walk_datums(v, f"{path}/{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk_datums(v, f"{path}/{i}")


def previous_version(path: Path):
    rel = path.relative_to(ROOT).as_posix()
    try:
        text = subprocess.run(["git", "show", f"HEAD:{rel}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        return json.loads(text)
    except Exception:
        return None


def main(argv: list[str]) -> int:
    errors: list[str] = []
    flags: list[str] = []

    # 1. Registry files match their schemas, ids are unique, cross-references resolve.
    reg = {}
    for name, schema in [("specialties", "specialty"), ("conditions", "condition"), ("places", "place"), ("sources", "source")]:
        items = json.loads((REGISTRY / f"{name}.json").read_text())
        reg[name] = items
        v = validator(schema)
        for i, item in enumerate(items):
            for e in v.iter_errors(item):
                errors.append(f"registry/{name}.json[{i}] {e.message}")
        key = "fips" if name == "places" else "id"
        ids = [it.get(key) for it in items]
        dupes = {x for x in ids if ids.count(x) > 1}
        if dupes:
            errors.append(f"registry/{name}.json duplicate ids: {sorted(dupes)}")

    spec_ids = {s["id"] for s in reg["specialties"]}
    for s in reg["specialties"]:
        if s.get("parent") and s["parent"] not in spec_ids:
            errors.append(f"specialty {s['id']}: unknown parent {s['parent']}")
    for c in reg["conditions"]:
        for s in c["specialties"]:
            if s not in spec_ids:
                errors.append(f"condition {c['id']}: unknown specialty '{s}'")
    source_ids = {s["id"] for s in reg["sources"]}

    # 2. Every number in data/ is a valid, cited datum; compare with the last published version.
    dv = validator("datum")
    for f in sorted(DATA.rglob("*.json")):
        rel = f.relative_to(ROOT).as_posix()
        doc = json.loads(f.read_text())
        old = dict(walk_datums(previous_version(f) or {}))
        for p, d in walk_datums(doc):
            for e in dv.iter_errors(d):
                errors.append(f"{rel}{p}: {e.message}")
            if d.get("source") not in source_ids:
                errors.append(f"{rel}{p}: unknown source '{d.get('source')}'")
            prev = old.get(p)
            if prev is None:
                continue
            a, b = prev.get("value"), d.get("value")
            if a is not None and b is None:
                flags.append(f"{rel}{p}: value disappeared (was {a})")
            elif a and b is not None and abs(b - a) / abs(a) > SWING and max(abs(a), abs(b)) >= 20:
                flags.append(f"{rel}{p}: changed {a} -> {b}")

    report = ["## Data quality report", ""]
    report += [f"- ERROR: {e}" for e in errors] or ["- No errors."]
    report += [f"- REVIEW: {x}" for x in flags] or ["- Nothing flagged for review."]
    text = "\n".join(report)
    print(text)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as fh:
            fh.write(text + "\n")
    Path(ROOT / ".checks-report.md").write_text(text + "\n")
    return 1 if errors else (2 if flags else 0)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
