# Study Plaza 学习广场

A daily bilingual (中文 / English) website with 10 finance & politics headlines, 10 science highlights, and a study section (lecture, review, exercises, spaced review) covering calculus, linear algebra, probability & statistics, genetics, molecular biology, biochemistry and general physics.

- `index.html` — the site; it reads `data/manifest.json` and `data/days/*.json`.
- `src/` — Python sources for each day's content; `src/build.py` builds the JSON.
- `progress.json` — curriculum progress; `RUNBOOK.md` — the daily update steps.
