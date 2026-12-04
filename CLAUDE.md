# Bill of Health — instructions for Claude sessions

The owner is a medical student building this mostly for learning, for classmates, and as a public portfolio piece. Claude does most of the building; the owner reviews. Explain things in plain language and keep chat replies short.

The full plan is `docs/PLAN.md`. Read it before starting a phase. Update it when a decision changes.

## Hard rules (never break these)
- **No patient information anywhere.** No free-text inputs about patients. Stories are hypothetical, built from data, and labeled "Hypothetical. Not a real person."
- **No named individuals.** Physician pay is a range for a role. Nonprofit executive pay is shown by job title only. No resident salaries.
- **No bare numbers.** Every number in `data/` is a datum (`schemas/datum.schema.json`) with source, data year, confidence, and retrieval date. `modeled` numbers must state their method.
- **Never invent a value.** If a source has no value, store `null`; don't estimate silently.
- Respect source terms (`registry/sources.json` → `terms`). HCUP: never show counts below 11. Medscape/Doximity: cite facts, don't copy tables. CPT descriptions are AMA-copyrighted: show codes only.
- Frame race as ancestry and social conditions, not biology. Neutral tone, people-first language.

## How the code is organized
- `registry/`: hand-reviewed shared IDs (specialties, conditions with ICD-10, places with FIPS, sources). Everything links through these.
- `pipeline/fetchers/<name>.py`: one module per source with a `run()` that returns the paths it wrote. Register it in `pipeline/run.py`. Use `common.datum()`, `common.get_json()`, `common.write_data()`.
- `pipeline/checks.py`: schema and cross-reference checks, plus a flag on any number that swings >50% from the last committed version. Exit 1 = broken, 2 = needs review.
- `site/`: static site; `./preview.sh` builds `_site/` like the deploy workflow does.
- Workflows: `deploy.yml` (push to main), `refresh-data.yml` (monthly; flagged refreshes go to a branch + issue), `validate.yml`.

## Before you push
- `python -m pipeline.checks` passes (exit 0, or exit 2 with the flags explained).
- New sources are in `registry/sources.json` with honest `limits`. Set `status: live` only once data from the source is actually published.
- A building goes live only when it meets the "definition of done" in `docs/PLAN.md`.
