"""Build data for the Masai_Classes site from Desktop\\Claude\\Masai\\Classes.
Copies each Readable.md (and the images it links) into notes/<folder>/, copies ASSIGNMENTS.md and the
learning tracker, and writes data/classes.json. Re-run any time notes change:
    python -I tools/build.py
"""
import importlib.util, json, os, re, shutil, urllib.parse

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLASSES = os.path.join(os.path.dirname(SITE), "Classes")
NEW = os.path.join(os.path.dirname(SITE), "masai_class_git_2.0")  # notes and pictures; everything else still comes from Classes

MODULES = [
    {"id": 1, "name": "Module 1", "range": [0, 8], "exam": "2026-08-22", "label": "Academic Sessions 1–8"},
    {"id": 2, "name": "Module 2", "range": [9, 14], "exam": "2026-09-19", "label": "Academic Sessions 9–14"},
    {"id": 3, "name": "Module 3", "range": [15, 22], "exam": "2026-10-10", "label": "Academic Sessions 15–22"},
    {"id": 4, "name": "Module 4", "range": [23, 28], "exam": "2026-10-31", "label": "Academic Sessions 23–28"},
    {"id": 5, "name": "Module 5", "range": [29, 36], "exam": "2026-12-12", "label": "Academic Sessions 29–36"},
    {"id": 6, "name": "Module 6", "range": [37, 99], "exam": "2027-01-24", "final": True, "label": "Academic Sessions 37 onward"},
]

def module_for(num, date):
    if num is not None:
        for m in MODULES:
            if m["range"][0] <= num <= m["range"][1]:
                return m["id"]
    for m in MODULES:  # workshops: first module whose exam is on/after the date
        if date <= m["exam"]:
            return m["id"]
    return MODULES[-1]["id"]

def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

def words(t):
    return len(re.sub(r"```mermaid.*?```", "", t, flags=re.S).split())

# static class pages (tools/classpages.py); loaded by path because python -I skips the script folder
_spec = importlib.util.spec_from_file_location("classpages", os.path.join(SITE, "tools", "classpages.py"))
classpages = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(classpages)
PAGE_SLUG = classpages.page_slug

# class map rows
rows = []
for line in read(os.path.join(CLASSES, "class-map.md")).splitlines():
    if line.startswith("| Class") or line.startswith("| Workshop"):
        c = [x.strip() for x in line.strip("|").split("|")]
        rows.append({"folder": c[0], "portal": c[1], "date": c[2], "topic": c[3]})

# assignment status per class key
assign = {}
for line in read(os.path.join(CLASSES, "ASSIGNMENTS.md")).splitlines():
    m = re.match(r"\|\s*(W [^|]+|\d\d)\s*\|[^|]*\|\s*(Done|Partly|Not started)\s*\|", line)
    if m:
        assign.setdefault(m.group(1).strip(), []).append(m.group(2))

notes_dir = os.path.join(SITE, "notes")
shutil.rmtree(notes_dir, ignore_errors=True)
out = []
for r in rows:
    folder = r["folder"]
    src = os.path.join(CLASSES, folder)
    is_ws = folder.startswith("Workshop")
    num = None if is_ws else int(folder.split()[1])
    key = f"{num:02d}" if num is not None else "W " + {"2026-09-27": "27 Sep", "2026-10-04": "4 Oct", "2026-10-17": "17 Oct"}.get(r["date"], r["date"])
    note_src = os.path.join(NEW, folder)
    readable = os.path.join(note_src, "Workshop - Notes.md" if is_ws else f"Class {num:02d} - Notes.md")
    if not os.path.exists(readable):  # a class that isn't redone yet
        note_src = src
        readable = os.path.join(src, "Workshop - Readable.md" if is_ws else f"Class {num:02d} - Readable.md")
    has = os.path.exists(readable)
    wc = 0
    slug = folder
    if has:
        t = read(readable)
        wc = words(t)
        dst = os.path.join(notes_dir, slug)
        os.makedirs(dst, exist_ok=True)
        shutil.copy2(readable, os.path.join(dst, "note.md"))
        pdf = readable[:-3] + ".pdf"
        if os.path.exists(pdf):
            shutil.copy2(pdf, os.path.join(dst, "note.pdf"))
        for img in re.findall(r"\]\((images/[^)\s]+)\)", t):
            ip = os.path.join(note_src, urllib.parse.unquote(img))
            if os.path.exists(ip):
                os.makedirs(os.path.join(dst, "images"), exist_ok=True)
                shutil.copy2(ip, os.path.join(dst, urllib.parse.unquote(img)))
    # class work ("What I made"): Classes/<folder>/deliverable/ is copied as-is and listed
    made = []
    dsrc = os.path.join(src, "deliverable")
    if has and os.path.isdir(dsrc):
        # a file with DRAFT in its name is still waiting for review: never copied, never listed
        draft = lambda n: "DRAFT" in n.upper()
        shutil.copytree(dsrc, os.path.join(notes_dir, slug, "deliverable"), dirs_exist_ok=True,
                        ignore=lambda _dir, names: [n for n in names if draft(n)])
        for root, _, files in os.walk(dsrc):
            for fn in sorted(f for f in files if not draft(f)):
                made.append(os.path.relpath(os.path.join(root, fn), dsrc).replace(os.sep, "/"))
        made.sort(key=lambda p: (p.count("/"), p.lower() != "readme.md", p.lower()))
    if has and not made:  # no class work on the page yet: drop the sentence that points to it
        np = os.path.join(notes_dir, slug, "note.md")
        t = re.sub(r"(?<=[.\n])[^.\n|]*\bwith my class work\.", "", read(np))
        with open(np, "w", encoding="utf-8") as f:
            f.write(t)
    if has:  # hidden credit on top of the note file, so a copy from the repo carries the author; classpages.py leaves it out of the page
        np = os.path.join(notes_dir, slug, "note.md")
        t, when = read(np), os.path.getmtime(np)
        with open(np, "w", encoding="utf-8") as f:
            f.write(f"<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/{PAGE_SLUG(folder)}/ . Share with this credit and link; terms in LICENSE.txt -->\n\n" + t)
        os.utime(np, (when, when))  # the page shows the note's own date
    st = assign.get(key, [])
    if not st:
        a = "none"
    elif all(s == "Done" for s in st):
        a = "done"
    elif any(s in ("Done", "Partly") for s in st):
        a = "partly"
    else:
        a = "open"
    out.append({
        "key": key, "num": num, "folder": folder, "slug": slug, "date": r["date"],
        "topic": folder.split(" - ", 1)[1], "detail": r["topic"], "portal": r["portal"],
        "module": module_for(num, r["date"]), "workshop": is_ws,
        "notes": has, "words": wc, "pdf": has and os.path.exists(readable[:-3] + ".pdf"), "assignment": a, "assignmentCounts": {s: st.count(s) for s in set(st)},
        "made": made, "page": PAGE_SLUG(folder) if has else None,
    })

out.sort(key=lambda x: (x["date"], x["num"] if x["num"] is not None else 99))
os.makedirs(os.path.join(SITE, "data"), exist_ok=True)
with open(os.path.join(SITE, "data", "classes.json"), "w", encoding="utf-8") as f:
    json.dump({"modules": MODULES, "classes": out}, f, indent=1, ensure_ascii=False)
# assignments, newest first: only what a visitor needs (the tracker's laptop paths and my to-do lists stay private)
WORK = {"11": "https://samsm.vercel.app/upi-wrong-payment-recovery/", "13": "https://samsm.vercel.app/upi-wrong-payment-recovery/", "20": "https://samsm.vercel.app/hiremate-survey/"}
by_key, todo = {c["key"]: c for c in out}, []
for line in read(os.path.join(CLASSES, "ASSIGNMENTS.md")).splitlines():
    m = re.match(r"\|\s*(W [^|]+|\d\d)\s*\|\s*([^|]*?)\s*\|\s*(Done|Partly|Not started)\s*\|", line)
    if m:
        k = m.group(1).strip()
        c = by_key[k]
        todo.append({"label": "Workshop" if c["workshop"] else "Class " + k, "topic": c["topic"], "date": c["date"], "text": m.group(2), "status": m.group(3),
                     "url": WORK.get(k) or f"classes/{c['page']}/"})
todo.sort(key=lambda t: t["date"], reverse=True)
with open(os.path.join(SITE, "data", "assignments.json"), "w", encoding="utf-8") as f:
    json.dump(todo, f, indent=1, ensure_ascii=False)

# one static HTML page per class note: classes/<page>/index.html
head = read(os.path.join(SITE, "tools", "head.html"))
v = re.search(r'^V = "([^"]+)"', read(os.path.join(SITE, "tools", "pages.py")), re.M).group(1)
urls = classpages.write(SITE, MODULES, out, head, v)
with open(os.path.join(SITE, "data", "class-urls.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(urls) + "\n")
print(f"{len(out)} classes, {sum(c['notes'] for c in out)} with notes, {len(urls)} static class pages")
