# Recruiting Cockpit

A single-file dashboard for weekly recruiting funnel health. Paste your weekly
numbers, get pass rates, week-over-week deltas, trend charts — and a plain
flag for **where the funnel is leaking** that week.

No backend, no build step. Just `index.html`.

## Run it

**Locally (quickest):** open `index.html` in a browser. Paste data, it stores
in your browser (localStorage) so weeks accumulate. Use **Load sample data**
only when served over http (see below) — otherwise use **Import JSON**.

**Over http (enables Load sample data):**
```
python3 -m http.server 8000
```
Then visit http://localhost:8000

**GitHub Pages (real URL):** repo Settings → Pages → deploy from this branch,
root folder. The dashboard loads at the Pages URL.

## Data format

Paste a header row + one row per week. First column is the week label, the
rest are stage counts. Tab- or comma-separated (copy straight from Sheets):

```
week    Applied  Screened  Interviewed  Panel  Offer  Hired
2026-W21  230       90        42          29     10     6
```

Re-pasting a week that already exists updates it. Stage names are read from
your header, so you can rename or reorder stages.

## What it shows

- **KPIs:** latest week, top-of-funnel volume, panel-stage rate (target 70%),
  and overall Applied→Hired conversion — each with its week-over-week delta.
- **Conversion table:** every stage-to-stage pass rate vs. the prior week.
- **Leak flag:** the single step with the biggest negative WoW drop.
- **Trends:** volume by stage and conversion % by step, across all weeks.

## Backup / portability

**Export JSON** saves all weeks to a file. **Import JSON** restores them. The
seed file `data/weeks.json` shows the exact shape.

## Phase 2 (later)

Replace manual paste with an automated weekly pull from the ATS (Ashby) via
n8n or Apps Script, writing `data/weeks.json`. The dashboard already reads that
shape, so the pipeline drops in without UI changes.
