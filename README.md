# Bill of Health

**Who pays, who earns, and who carries the cost of care.**

In any exam room there's a patient, a parent, a med student and an attending. Behind the wall are a hospital, an insurer and a drug company. Bill of Health shows what each of them pays, earns and carries, using public data where every number cites its source.

Built by a medical student, for medical students and anyone curious.

> Status: **Phase 0 — foundation.** See the full plan in [`docs/PLAN.md`](docs/PLAN.md).

## Ground rules

- **No patient information, ever.** The site has no place to enter it.
- **No named individuals.** Pay is shown as ranges for roles; nonprofit executive pay is shown by job title only.
- **Every number has a source, a year and a confidence tag** (`measured`, `estimated` or `modeled`).
- **Stories are hypothetical.** Portraits are built from data and labeled "not a real person."

## How it works

```
registry/   Hand-reviewed lists: specialties, conditions (with ICD-10 codes), places (FIPS), sources.
            These shared IDs are what connect every part of the site.
pipeline/   Python scripts that fetch public data, keyed off the registry.
data/       The fetched data (generated; every number is a cited "datum").
schemas/    The rules every registry entry and every number must follow.
site/       The website (GitHub Pages).
docs/       The plan.
```

GitHub Actions does the work:

| Workflow | When | What |
|---|---|---|
| `refresh-data.yml` | Monthly, or by hand | Fetches fresh data and runs quality checks. Clean results publish automatically; anything suspicious opens an issue for review instead. |
| `deploy.yml` | Every push to `main` | Checks the data, then publishes the site. |
| `validate.yml` | Every other branch / pull request | Runs the checks. |

## Run it yourself

```bash
pip install -r pipeline/requirements.txt
python -m pipeline.run                 # fetch everything + run checks
python -m pipeline.run clinicaltrials  # just one fetcher
python -m pipeline.checks              # checks only
./preview.sh                           # preview the site at http://localhost:8000
```

Some sources need a free API key, set as an environment variable locally or as a GitHub Actions secret:

| Secret | Get one at |
|---|---|
| `CENSUS_API_KEY` | https://api.census.gov/data/key_signup.html |

## Adding a condition

Add one record to `registry/conditions.json` (name, ICD-10 codes, specialties, trial search term). Every fetcher picks it up on the next run. `python -m pipeline.checks` tells you if anything is wrong.
