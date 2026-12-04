# Bill of Health — Project Plan (v2)

> **The idea:** In any exam room there's a patient, a parent, a med student and an attending. Behind the wall are a hospital, an insurer and a drug company. This site shows what each of them pays, earns and carries, **in numbers and in stories**, so the people who'll become doctors understand the whole room.

Name: **Bill of Health** (repo: `BillOfHealth`). "Rotation Ledger" is the name of the student-side building.

---

## 1. Guiding principles

1. **Numbers open the door; stories make people stay.** Every money figure sits next to the people it lands on.
2. **Layers, not word vomit.** Every page has three depths:
   - **Glance:** 3–5 numbers or one story card.
   - **Explore:** charts and breakdowns.
   - **Rabbit hole:** sources, papers, raw data.
3. **Every number cites a source.** Each one shows its source, the data year and a confidence tag:
   - `measured`: taken straight from a dataset
   - `estimated`: from a published range
   - `modeled`: our own calculation, with the method shown
4. **Automated by default.** Scripts fetch the data. Humans review it; they don't type it in.
5. **No patient info, ever. No named individuals, except public authors of published stories.**
6. **Dignity over shock.** Neutral tone, people-first language. Never reduce a community to its worst statistic.
7. **No empty buildings.** A section doesn't go public until it meets its "definition of done" (section 4).

---

## 2. The city map: nine buildings

Every building is planned now. Each one opens to the public only when it meets its definition of done.

| # | Building | Question it answers | Who it's for |
|---|---|---|---|
| 1 | **The Ledger** | What am I paying to be here, and what did my attending earn meanwhile? | Med students |
| 2 | **The Physician** | What is life like in this specialty: pay, hours, burnout, satisfaction, pay gaps? | Students, public |
| 3 | **The Condition Library** | What does this illness cost, who pays, and who gets it? | Everyone |
| 4 | **The Neighborhood** | What is life like where these patients live: income, coverage, debt, access? | Everyone |
| 5 | **Follow the Money** | Where do the dollars go: insurers, drug companies, hospitals? | Everyone |
| 6 | **Stories** | What is this actually like for the people living it? | Everyone |
| 7 | **What Changes It** | Which policies drive this, and what can anyone do? | Everyone |
| 8 | **Methods & Sources** | Why should I trust any of this? | Skeptics, faculty, program directors |
| 9 | **Your Year** | My whole year in one view, to keep or share | Med students |

**Infrastructure** (the roads and utilities every building uses):
- the data pipeline
- shared IDs
- citation system
- quality checks
- privacy rules
- review step for AI-written portraits

### The roads: shared IDs that connect every building

Every piece of data is tagged with standard codes, so every building automatically links to every other:

| Thing | Standard ID |
|---|---|
| Specialty | AAMC specialty list |
| Condition | ICD-10 code |
| Procedure | CPT / HCPCS code |
| Drug | RxNorm / NDC code |
| Place | County FIPS code |
| Hospital | CMS certification number |
| Insurer | NAIC company code |
| Drug company | SEC company ID |

For example, the **sickle cell** page automatically knows:
- its drugs → which companies make them
- its insurer mix → those insurers' profit margins
- your county → local income and coverage
- stories tagged with the same code

Nobody hand-links anything. This is what stops the site from becoming a pile of disconnected pages.

---

## 3. Building specs

### Building 1 — The Ledger (student side)

**Inputs:** specialty, state, school (or type in tuition), days on rotation, hours per day, academic vs. private setting.

**Glance:**
- Attending's estimated earnings during your rotation (a range)
- Your cost per day and per hour
- Loan interest that built up during the rotation

**Explore:**
- Running total across rotations
- Cost of the whole degree, including interest
- What your hours would be worth at minimum wage vs. at attending pay (an honest look at what clinical years really cost students)

**Data:**
- AAMC tuition & fees
- Federal loan rates
- Pay estimates from Building 2

### Building 2 — The Physician

**Glance:**
- Yearly pay (range; academic vs. private)
- Hours per week
- Burnout %
- "Would choose this specialty again" %

**Explore:**
- Pay by state, adjusted for cost of living
- Gender pay gap
- Why it pays what it does (procedures vs. thinking work, payer mix)
- Training length and debt vs. lifetime earnings
- Workforce shortage in your state (HRSA)

**Rabbit hole:**
- Burnout and suicide research
- Who matches into this specialty (AAMC data)

**Specialties at launch:**
- The 8 core clerkships
- About 20 common subspecialties, including pediatric heme-onc

### Building 3 — The Condition Library

**Two tiers.** This is deliberate.

**Tier A, Featured (about 12 conditions at launch):** full pages.

| Specialty | Featured conditions |
|---|---|
| Pediatric heme-onc | Sickle cell disease; ALL |
| Internal medicine | Type 2 diabetes; heart failure; COPD |
| Pediatrics | Asthma |
| OB/GYN | Preterm birth / NICU |
| Psychiatry | Opioid use disorder; schizophrenia |
| Neurology | Stroke |
| Oncology | Breast cancer |
| Nephrology | End-stage kidney disease / dialysis |

Each Featured page has:
- Glance stats
- A money-flow diagram
- Drugs and their makers
- Who it affects, and why
- Where it hits hardest (map)
- Stories
- Related policy
- Key papers
- Open clinical trials

**Tier B, Library (about 150–200 conditions):** every bread-and-butter condition for every specialty.
- Same template, filled entirely by automated data: cost, payer mix, drugs, demographics, trials.
- Clearly labeled "data profile."
- A Tier B page is complete as a data page, not an empty Featured page.
- A condition gets promoted to Tier A once it has stories and curated content.

**Must get right:**
- **Race is not biology.** Frame risk by ancestry and social conditions. For example:
  - Sickle cell trait is common in people of African, Hispanic, Middle Eastern, South Asian and Mediterranean ancestry.
  - Worse outcomes come mostly from access, racism and poverty, not genes.
  - Program directors notice this.
- **The bill isn't the whole cost.** Show the costs that sit outside the bill too:
  - Medicaid underpayment
  - caregiver lost wages
  - travel
  - missed school
  - ER pain-treatment delays
  - research funding gaps

### Building 4 — The Neighborhood

Pick any U.S. county; Galveston, TX is the first example.

**Glance:**
- Median income by race vs. the U.S.
- % uninsured
- Medical debt in collections
- Social vulnerability score

**Explore:**
- Distance to specialty care (e.g., pediatric oncology centers)
- Hospital payer mix
- Food insecurity
- Medicaid/CHIP enrollment trends

**Data (all automated):**
- Census ACS
- CDC Social Vulnerability Index
- Area Deprivation Index
- Urban Institute medical debt data
- USDA food access data
- CMS hospital data

### Building 5 — Follow the Money

**Insurers:**
- Revenue and profit
- Medical loss ratio (the share of premiums spent on actual care)
- Which Medicaid managed-care plans run in your state

**Drug companies:**
- Revenue from the drugs in Building 3
- Price history
- Medicare/Medicaid spending

**Hospitals:**
- Finances
- Uncompensated care
- Medicaid shortfall
- Charity-care policy
- **Nonprofit executive pay, by job title only**

**Data:**
- SEC EDGAR
- CMS medical loss ratio files
- Medicare Part D and Medicaid drug spending
- NADAC drug prices
- CMS hospital cost reports
- ProPublica nonprofit tax filings (Form 990)

### Building 6 — Stories (hypothetical only)

**Decision: every story is made up by AI from real data. No real stories until the very last phase, and maybe never.**

- **Composite portraits.** A realistic, made-up person built from the data for one condition in one county. Example: *"Meet a parent in Galveston County raising a child with sickle cell: hourly job, two clinic trips a month, 40 minutes each way, lost wages from every admission."*
- **Every number in a portrait links to its source.** The person is fictional; the facts are real.
- **Labeled on every card:** *"Hypothetical. Not a real person. Built from public data."*
- **Generated from data, not from anyone's memory of a patient**, so a portrait can never accidentally describe a real child.
- **Each one is reviewed for stereotyping before publishing.** Portraits vary in jobs, family structures and ancestries, reflecting the real data rather than a single stereotype.
- **Portraits can be from other points of view too:** the attending (hours, debt, burnout), the student (tuition, hours), the parent, the patient. That covers the whole room.

**Not built (deferred to the optional last phase, only if wanted):**
- Real published stories
- Student reflections
- First-person submissions

Nobody can type a patient story into the site, so there's no HIPAA risk from users.

### Building 7 — What Changes It

Turns "this is bad" into "here's why, and here's what helps."

**Policy explainers, tied to conditions and places.** For example:
- Texas did not expand Medicaid. Kids can be covered while their parents aren't.
- The 2023–24 Medicaid "unwinding" removed many Texas kids from coverage.
- The No Surprises Act
- Hospital price-transparency rules
- 340B drug pricing
- The CMS gene therapy access model for sickle cell

**Resources for families:**
- Nonprofit hospital financial assistance (legally required)
- Medicaid/CHIP enrollment
- Condition foundations

**Ways to help:** advocacy organizations, volunteering, policy contacts.

### Building 8 — Methods & Sources

- Every dataset: what it is, its year, its limits, and how we use it
- Every calculation, written out
- Changelog of data updates
- "Report an error" button
- Known gaps

This building is what a skeptical program director or faculty member will check.

### Building 9 — Your Year

- Your rotations, totals, and the conditions you saw (by category)
- A shareable summary card
- Starts in your browser with export/import; accounts later (Supabase)
- Optional AI-written summary built *only* from your stored numbers, with citations

---

## 4. Definition of done (when a building may open)

A building is public only when all of these are true:
- [ ] Every number has a source, year and confidence tag
- [ ] Automated refresh works, or the semi-manual step is documented
- [ ] Glance / Explore / Rabbit hole all have real content
- [ ] It links to the other buildings through the shared IDs
- [ ] It works on a phone
- [ ] Spot-checked by you; for patient-facing content, ideally by someone with lived experience or an advocacy organization
- [ ] Methods page entry written

---

## 5. How people move through the city (information plan, not UI yet)

Three front doors:
1. **"I'm on a rotation"**: pick a specialty → Ledger + Physician → the rotation's common conditions → Featured condition → its stories, place and money.
2. **"I want to understand a condition"**: Condition Library → everything linked to it.
3. **"I want to understand a place"**: Neighborhood → which conditions hit hardest there → its hospitals and insurers.

Every page ends with **"Keep going"** links to related buildings, so curious people can go deeper and casual users can stop.

---

## 6. Automation plan

| Data | Automation |
|---|---|
| Census ACS, CDC SVI, ADI, CMS fee schedules, NADAC, Medicare Part D, ClinicalTrials.gov, SEC EDGAR, CMS medical loss ratio files, CMS hospital cost reports, ProPublica 990s, federal loan rates, BLS/BEA, MEPS | **Fully automatic.** GitHub Actions run monthly or quarterly, depending on each source. |
| Medscape / Doximity / AAMC reports, Texas Medicaid fee schedule | **Yearly.** Script + Claude extract the tables, you review the diff. |
| Condition list + codes | Claude drafts it from shelf-exam outlines; you skim once; it grows from there. |
| Hypothetical portraits | Claude drafts them from the data; human review before publishing. |

**Quality checks run on every refresh.** Each check flags the change for review instead of publishing it:
- A number moved more than X% since the last refresh
- A number is missing
- A source's file format changed

---

## 7. Challenges (pushback on the plan so far)

1. **"All buildings from the start" vs. "no empty buildings" pull against each other.**
   - **Fix:** plan every building now and build the shared IDs for all of them up front.
   - Open each building only when it's done.
   - Condition pages come in two honest tiers, not 200 thin ones.
2. **Stories: resolved.** Hypothetical AI portraits built from data, clearly labeled. The site has no free-text input about patients anywhere, which removes the HIPAA risk.
3. **"How much is my attending making" vs. "compassion."**
   - On a residency application, a salary-gawking tool and a health-equity tool read very differently.
   - Keep the Ledger as the **hook**, but lead the site with the whole-room idea.
   - Frame the Ledger around *what training costs students*, not curiosity about one person's pay.
4. **"Insurance is screwing patients" needs evidence, not tone.**
   - Sometimes the villain is an insurer. Often it's policy (no Medicaid expansion), a drug price, or a hospital's billing.
   - Show the flow and let readers judge. That's more convincing *and* safer.
5. **One wrong public number hurts credibility.**
   - Hence: confidence tags, quality checks, a methods page, an error button and a changelog.
6. **Turn it into scholarship. This is the biggest upgrade available.**
   - Get a **faculty advisor**; peds heme-onc attendings and health-equity faculty love this kind of project.
   - A poster or abstract (e.g., "a public tool for teaching the economics of care") counts for far more on a residency application than a website alone.
   - Public data only, so IRB review is likely not needed. Confirm with your school if you publish.
7. **Data licensing.**
   - Medscape/Doximity: cite the facts, don't copy whole tables.
   - Hospital stay data (HCUP): never show counts under 11.
   - Published stories: short quotes + links, or permission.
8. **Who maintains it after Match?**
   - Automation covers the data.
   - Open-source it so future students can take it over.
9. **Spanish.** Galveston and much of Texas has a large Spanish-speaking population. Put Spanish on the roadmap for the Stories and What Changes It buildings.

**Considered and cut, for now:**
- International comparisons (e.g., what sickle cell care costs in the UK). Interesting, but a whole extra building.
- Real-time hospital price lookups. The data is still too messy.
- A comments section. Too much moderation work.

---

## 8. Build order

| Phase | Buildings / work | Notes |
|---|---|---|
| 0 | Infrastructure: repo, GitHub Pages, shared IDs, citation system, pipeline skeleton, quality checks, Methods stub | Foundation for everything |
| 1 | Ledger + Physician | The hook, and quick to make useful |
| 2 | Condition Library (Tier B for all conditions, Tier A for sickle cell + ALL first) + Neighborhood | The heart of the data |
| 3 | Stories: hypothetical portraits built from data | The heart of the empathy |
| 4 | Follow the Money + What Changes It | System level + action |
| 5 | Your Year + accounts + AI summary; Spanish | Polish |
| 6 (optional, maybe never) | Real stories: published voices, then consented submissions | Only after everything else is done |

Methods & Sources grows in every phase; it is never "done later."

---

## 9. Open decisions

- [x] Nonprofit hospital executive pay: show by **job title only**
- [x] No resident salaries / no named individuals
- [x] Repo: arcarroll95/BillOfHealth (public)
- [x] Project name: Bill of Health (for now)
- [x] Stories: hypothetical AI portraits only; real stories are an optional last phase
- [ ] Find a faculty advisor / aim for a poster or abstract?

