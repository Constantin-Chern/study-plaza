# Study Plaza daily update runbook

Site: artifact slug `ccb6615f-ddb0-4add-b646-0b50042a893f` (title 学习广场 Study Plaza), published from files.
Folder: `/mnt/project-files/study-plaza/` (network mount: use trailing slash, re-read shared files before writing).

Files:
- `index.html` app shell (do not rewrite unless fixing a bug).
- `data/manifest.json` list of days (newest first). `data/days/YYYY-MM-DD.json` one per day. Old day files stay on the artifact as the archive.
- `src/syllabus.py` master syllabus per subject (ORDER of 7 subjects, each a list of lessons).
- `src/day_YYYY_MM_DD_news.py` defines NEWS_NOTE {zh,en}, POLITICS (exactly 10), SCIENCE (exactly 10). Copy the shape of the newest existing file.
- `src/day_YYYY_MM_DD_study.py` defines STUDY {subject_id: {...}} for all 7 subjects. Copy the shape of the newest existing file.
- `src/build.py DATE` builds the day JSON, updates manifest.json and progress.json.
- `progress.json` last lesson index per subject + history. Source of truth for where each subject continues.

## Daily steps (target date = today in America/New_York; the scheduled task fires daily 05:45 UTC = 13:45 Beijing ≈ 00:45 ET, so the edition covers the previous ET day)
0. If `data/days/<target date>.json` already exists and progress.json history has that date, today's edition is already out: stop, change nothing, and report that. (The first edition, 2026-12-08, was built by hand that morning.)
1. Read progress.json, syllabus.py and the newest day files (news + study) to copy the exact data shape.
2. News, finance & politics: 10 most important items of the last ~24h. Preferred outlets BBC, NYT, Reuters, Lianhe Zaobao; their sites block this environment's fetchers, so use WebSearch (mode extended) for the day's events and link the best reachable credible source (AP/Reuters syndication, CNBC, Bloomberg, FT, Yahoo Finance, Nikkei, SCMP, Xinhua, etc.). If an article from the four outlets appears in results, prefer it. Every item: tag_zh/tag_en, title_zh/title_en, zh/en summary (80–150 字 / 60–110 words, say why it matters), 1–3 working https links. Verify facts with at least one fetched page. Avoid repeating yesterday's stories unless there is a real development.
3. Science: 10 items from the last ~7 days: Nature portfolio, Science, Cell, NEJM/Lancet/JAMA, PRL/PRX, JHEP, Annals/Inventiones/JAMS/Acta (math), arXiv/bioRxiv/medRxiv preprints. Prefer DOI links (https://doi.org/...) plus a news/press link. Mix fields (math, physics, bio/med, other). Mark preprints as not peer reviewed.
4. Study: for each of the 7 subjects, lesson index = progress last_lesson_index + 1 (title from syllabus). Level: strong high-school student, following MIT/Stanford/Princeton/Harvard courses named in syllabus refs. Each subject: reading (textbook sections), lecture blocks (5–9 blocks: h/p/m/ul/key, rigorous, worked example), review (blocks recapping the previous 1–2 lessons of THIS subject, with formulas), 4 exercises with full answers (mix routine + one harder), 2–3 spaced-review problems drawn from lessons 3, 7, 14, 30 days back (use progress.json history; fall back to earliest lessons or high-school foundations) with from_zh/from_en naming the lesson. STANDING RULE from the user: every exercise and review problem must be self-contained and state ALL data needed to solve it: constants (pKa, Ka, g, R, k, etc.) with values and units, temperature or other conditions, assumptions (complete dominance, no air resistance, equally likely outcomes, etc.) and any definition not in that day's lecture. Before building, re-read every question and check it can be answered from its own text alone. All text bilingual. Inline math $...$, display math in ["m", tex]. In Python files use escaped backslashes as in existing files. Allowed HTML in text: <b>, <i> only. Never put a bare $ for currency inside study text.
5. `cd /tmp && python3 -I /mnt/project-files/study-plaza/src/build.py YYYY-MM-DD` and `node --check` not needed unless index.html changed. Validate JSON parses.
6. Publish: get_artifact for the live version, then publish_files with slug, base_version, mode patch, files: index.html (only if changed), data/manifest.json, data/days/YYYY-MM-DD.json. Never remove old day files.
7. Update project memory `/channel_private/study-plaza.md` "Last run" line (date + lesson numbers). If something failed, say what in the run summary.
