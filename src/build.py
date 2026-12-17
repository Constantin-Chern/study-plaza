"""Build one day's JSON for the Study Plaza site.

Usage: python3 -I build.py YYYY-MM-DD
Expects src/day_YYYY_MM_DD_news.py (NEWS_NOTE, POLITICS, SCIENCE)
and src/day_YYYY_MM_DD_study.py (STUDY) next to this script.
Writes data/days/YYYY-MM-DD.json, updates data/manifest.json and progress.json.
"""
import importlib.util, json, sys, os, datetime

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)

def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(SRC, name + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

date = sys.argv[1]
tag = date.replace("-", "_")
news = load(f"day_{tag}_news")
study = load(f"day_{tag}_study")
syl = load("syllabus")
# Optional research digest (Bridge RNA and related), added 2026-12-17.
research = None
if os.path.exists(os.path.join(SRC, f"day_{tag}_research.py")):
    research = load(f"day_{tag}_research").RESEARCH
    assert research["items"], "research digest needs at least one item"
    for it in research["items"]:
        assert it.get("kind") in ("new", "context") and it.get("links"), "research item needs kind + links"

subjects = []
for sid in syl.ORDER:
    s = study.STUDY[sid]; meta = syl.SYLLABUS[sid]
    subjects.append({"id": sid, "zh": meta["zh"], "en": meta["en"], "refs": meta["refs"],
                     "lesson_no": s["lesson"] + 1, "total": len(meta["lessons"]), **s})
    if not all(k in s for k in ("title_zh", "lecture", "exercises", "spaced", "review")):
        sys.exit(f"missing fields in {sid}")

assert len(news.POLITICS) == 10 and len(news.SCIENCE) == 10, "need 10 + 10 news items"
day = {"date": date, "built_utc": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%MZ"),
       "note": news.NEWS_NOTE, "politics": news.POLITICS, "science": news.SCIENCE,
       "study": subjects}
if research: day["research"] = research
os.makedirs(os.path.join(ROOT, "data", "days"), exist_ok=True)
with open(os.path.join(ROOT, "data", "days", date + ".json"), "w") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)

mpath = os.path.join(ROOT, "data", "manifest.json")
man = json.load(open(mpath)) if os.path.exists(mpath) else {"days": []}
entry = {"date": date, "topics": {x["id"]: x["title_zh"] for x in subjects}}
man["days"] = [d for d in man["days"] if d["date"] != date] + [entry]
man["days"].sort(key=lambda d: d["date"], reverse=True)
json.dump(man, open(mpath, "w"), ensure_ascii=False, indent=1)

ppath = os.path.join(ROOT, "progress.json")
prog = json.load(open(ppath)) if os.path.exists(ppath) else {"subjects": {}, "history": []}
for x in subjects:
    prog["subjects"][x["id"]] = {"last_lesson_index": x["lesson"], "last_title": x["title_zh"], "last_date": date}
prog["history"] = [h for h in prog["history"] if h["date"] != date] + [{"date": date, "lessons": {x["id"]: x["lesson"] for x in subjects}}]
json.dump(prog, open(ppath, "w"), ensure_ascii=False, indent=1)
print("built", date, os.path.getsize(os.path.join(ROOT, "data", "days", date + ".json")), "bytes")
