"""Static class pages: classes/<page>/index.html, one per class note, with the note text in the HTML.
Called by tools/build.py after data/classes.json is written (SEO Pack C item 15, Dec 2026).
Search engines and link previews read these pages; class.html#<class> only forwards here now."""
import datetime, html, json, os, re, shutil, urllib.parse

import markdown
from PIL import Image

ORIGIN = "https://samsm.vercel.app/IITR/"
PERSON = "https://samsm.vercel.app/#person"
IMAGE = "https://samsm.vercel.app/assets/images/iitr.jpg"
ROOT = "../../"  # pages sit two folders below the site root
REPO = "https://github.com/cercit/IITR/blob/main/"
ARROW = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>'
LEFT, RIGHT = ARROW % "M20 12H4M10 6l-6 6 6 6", ARROW % "M4 12h16M14 6l6 6-6 6"
# the dial beside the title: its arc shows how far into the course this class is
DIAL = '<div class="s-dial intro-dial" aria-hidden="true"><div class="s-dial-disc"><svg viewBox="0 0 24 24"><path d="M12 6.5C10 5 7 4.5 3.5 5v13.5c3.5-.5 6.5 0 8.5 1.5 2-1.5 5-2 8.5-1.5V5C17 4.5 14 5 12 6.5zM12 6.5V20"/></svg></div><svg class="s-dial-arc" viewBox="0 0 160 160" focusable="false"><circle cx="80" cy="80" r="69" pathLength="100"/></svg></div>'
PREVIEWS = "assets/previews/"  # small copies of the big photos; the links still open the originals
HEAVY = 150 * 1024  # bytes: a photo above this gets a small copy
SHOWN = {"card": 262, "story": 768, "note": 840}  # px a photo is wide on a 1440 px screen, by place (style.css)
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def page_slug(folder):
    """'Class 26 - Metrics and Prioritisation' -> 'class-26-metrics-and-prioritisation'"""
    s = re.sub(r"[^a-z0-9]+", "-", folder.lower()).strip("-")
    return s


def enc(p):
    return "/".join(urllib.parse.quote(x) for x in p.split("/"))


def fmt_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS[int(m) - 1]} {y}"


def label(c):
    return "Workshop" if c["workshop"] else f"Class {c['num']:02d}"


def prep(md):
    """Make GitHub-style markdown read the same in Python-Markdown: a list or table straight after a
    paragraph needs a blank line before it."""
    out, prev, fence = [], "", False
    block = re.compile(r"^([-*+] |\d+\. |\|)")
    for line in md.splitlines():
        if line.startswith("```"):
            fence = not fence
        if not fence and block.match(line) and prev.strip() and not block.match(prev):
            out.append("")
        out.append(line)
        prev = line
    return "\n".join(out) + "\n"


def render(md, base):
    """Markdown -> HTML. Mermaid blocks become <pre class="mermaid"> (drawn in the browser);
    relative image paths point at the note's folder."""
    h = markdown.markdown(prep(md), extensions=["tables", "fenced_code", "sane_lists"], output_format="html")
    h = re.sub(r'<pre><code class="language-mermaid">(.*?)</code></pre>', r'<pre class="mermaid">\1</pre>', h, flags=re.S)
    if base:
        h = re.sub(r'(<img[^>]+src=")(?!https?:|data:|/)([^"]+)"', lambda m: f'{m.group(1)}{base}/{m.group(2)}"', h)
    # a table lies in a pressed well, a photo in a window (soft.css)
    h = h.replace('<table>', '<div class="table"><table>').replace('</table>', '</table></div>')
    h = re.sub(r'(<img(?![^>]+\.svg")[^>]*>)', r'<span class="s-window">\1</span>', h)
    # wide drawings: on a phone they scroll sideways, so that the words stay readable
    return re.sub(r'(<img[^>]+\.svg"[^>]*>)', r'<span class="fig" tabindex="0">\1</span>', h)


def preview(site, c, path, place):
    """Address of the picture to show for notes/<class>/<path>, and its size: the photo itself when it is light, else a
    .webp copy in assets/previews/ that is 1.6 times as large as it is shown."""
    src = os.path.join(site, "notes", c["slug"], path)
    with Image.open(src) as im:
        w, h = im.size
        if os.path.getsize(src) <= HEAVY:
            return ROOT + "notes/" + enc(c["slug"] + "/" + path), w, h
        need = SHOWN[place] * 1.6
        if place == "card":  # cut to 16 / 10 there, so a wide photo has to fill the height
            need = max(need, need * 10 / 16 * w / h)
        k = min(1, need / w)
        w, h = round(w * k), round(h * k)
        name = page_slug(os.path.splitext(path.split("/")[-1])[0])
        out = f"{PREVIEWS}{c['page']}-{name}{'' if place == 'card' else '-' + place}.webp"
        os.makedirs(os.path.join(site, PREVIEWS), exist_ok=True)
        alpha = "A" in im.getbands() and im.getchannel("A").getextrema()[0] < 255
        im.convert("RGBA" if alpha else "RGB").resize((w, h), Image.LANCZOS).save(os.path.join(site, out), "WEBP", quality=78, method=6)
    return ROOT + out, w, h


def light(h, site, c, place):
    """Photos inside a note or a write-up: the light copy, its size (so nothing jumps when it arrives), and only when it is near."""
    base = ROOT + "notes/" + enc(c["slug"]) + "/"

    def one(m):
        path = urllib.parse.unquote(m[2])
        if not os.path.exists(os.path.join(site, "notes", c["slug"], path)):
            return m[0]
        src, wide, high = preview(site, c, path, place)
        return f'{m[1]}{src}" width="{wide}" height="{high}" loading="lazy"{m[3]}'
    return re.sub(r'(<img[^>]+src=")' + re.escape(base) + r'([^"]+\.(?:png|jpe?g|webp))"([^>]*>)', one, h, flags=re.I)


def one_h1(body):
    """The page header holds the only h1. A write-up with a title of its own goes one level down (h1 to h2, h2 to h3 ...);
    a closing line of hashtags is a small line, not a title."""
    body = re.sub(r"(?<=\S)(\s*)<h1>([^<]* #[^<]*)</h1>\s*\Z", r'\1<p class="tags">\2</p>', body)
    if "<h1>" not in body:
        return "note-body", body
    return "note-body has-title", re.sub(r"<(/?)h([1-5])>", lambda m: f"<{m[1]}h{int(m[2]) + 1}>", body)


def plain(md):
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", md)
    return re.sub(r"[*_`#>]", "", t).strip()


def page_title(c):
    """At most 65 letters: with a long topic the ending gets shorter."""
    t = f"{label(c)}: {c['topic']}"
    return next((t + end for end in (" | Masai PM Course Notes", " | Masai PM Notes") if len(t + end) <= 65), t)


def describe(c, md):
    """Meta description: the first point of 'The class in one minute', after a short lead-in."""
    m = re.search(r"^## The class in one minute\s*\n+((?:[-*] .+\n?)+)", md, re.M)
    first = plain(m.group(1).splitlines()[0][2:]) if m else plain(c["detail"])
    lead = f"{label(c)} notes, {c['topic']} ({fmt_date(c['date'])}): " if not c["workshop"] else f"Workshop notes, {c['topic']} ({fmt_date(c['date'])}): "
    d = lead + first
    if len(d) > 160:
        d = d[:157].rsplit(" ", 1)[0].rstrip(",.;:") + "..."
    return d


# names and short forms that a file name can't spell properly
NAMES = {w.lower().replace("/", ""): w for w in ("mParivahan", "LinkedIn", "NotebookLM", "PhonePe", "ZestCart", "Spotify", "Groww", "India", "Mart", "Napkin", "cercit",
                                                 "AI", "PM", "UX", "JD", "PRD", "GTM", "CAC", "LTV", "A/B")}


def nice(f):
    f = re.sub(r"\.[^.]+$", "", f)
    f = " ".join(NAMES.get(w.lower(), w) for w in re.split(r"[-_]+", f))
    return f if f.split(" ")[0] in NAMES.values() else f[:1].upper() + f[1:]


def made_html(c, site):
    """'What I made': the class work in notes/<class>/deliverable/ (same layout as the old JS version)."""
    files = c.get("made") or []
    if not files:
        return ""
    base = ROOT + "notes/" + enc(c["slug"])
    d = base + "/deliverable/"
    gh = REPO + "notes/" + enc(c["slug"]) + "/deliverable/"
    pics = [f for f in files if re.search(r"\.(png|jpe?g|webp|gif)$", f, re.I)]
    rest = [f for f in files if f not in pics and f.lower() != "readme.md"]
    e = html.escape

    names = [nice(f.split("/")[-1]) for f in rest]

    def link(f):
        if names.count(nice(f.split("/")[-1])) > 1 and f.lower().endswith(".pdf"):
            return f'<li><a class="s-btn go-out" href="{gh + enc(f)}" target="_blank" rel="noopener">{e(nice(f.split("/")[-1]))} (PDF)</a></li>'
        folder = nice(f.split("/")[0]) + ": " if "/" in f else ""
        if re.search(r"\.html?$", f, re.I):
            return f'<li><a class="s-btn go-out" href="{d + enc(f)}" target="_blank" rel="noopener">{e(folder)}open and play</a></li>'
        return f'<li><a class="s-btn go-out" href="{gh + enc(f)}" target="_blank" rel="noopener">{e(folder + nice(f.split("/")[-1]))}</a></li>'

    story = ""
    readme = next((f for f in files if f.lower() == "readme.md"), None)
    if readme:
        p = os.path.join(site, "notes", c["slug"], "deliverable", readme)
        with open(p, encoding="utf-8") as fh:
            body = light(render(fh.read(), base + "/deliverable"), site, c, "story")
        kind, body = one_h1(body)
        # relative links: documents open on GitHub, everything else (games, images) from the site
        body = re.sub(r'(<a[^>]+href=")(?!https?:|#|mailto:|/)([^"]+)"',
                      lambda m: m.group(1) + (gh if re.search(r"\.(md|txt)$", m.group(2), re.I) else d)
                      + enc(urllib.parse.unquote(m.group(2))) + '"', body)
        story = f'<details class="made-story"{" open" if not any(f.lower().endswith(".md") for f in rest) and len(body) < 7000 else ""}><summary>Read the write-up</summary><div class="{kind}">{body}</div></details>'
    out = '<section class="made" aria-labelledby="made-h"><h2 id="made-h">What I made</h2>'
    if pics:
        out += '<div class="made-pics">' + "".join(
            f'<a href="{d + enc(f)}" target="_blank" rel="noopener"><span class="s-window"><img src="{preview(site, c, "deliverable/" + f, "card")[0]}" alt="{e(nice(f.split("/")[-1]))}" loading="lazy"></span><span>{e(nice(f.split("/")[-1]))}</span></a>'
            for f in pics) + "</div>"
    if rest:
        out += '<ul class="made-files">' + "".join(link(f) for f in rest) + "</ul>"
    return out + story + "</section>"


def chips(c):
    a = {"done": ("good", "Assignment done"), "partly": ("part", "Assignment partly"),
         "open": ("todo", "Assignment to do")}.get(c["assignment"], ("muted", "No assignment"))
    return f'<span class="chip good">Notes</span><span class="chip {a[0]}">{a[1]}</span>'


def write(site, modules, classes, head, v):
    head = head.replace('href="assets/', f'href="{ROOT}assets/')
    out_dir = os.path.join(site, "classes")
    shutil.rmtree(out_dir, ignore_errors=True)
    shutil.rmtree(os.path.join(site, PREVIEWS), ignore_errors=True)
    lst = [c for c in classes if c["notes"]]
    urls = []
    for i, c in enumerate(lst):
        with open(os.path.join(site, "notes", c["slug"], "note.md"), encoding="utf-8") as fh:
            md = re.sub(r"\A<!-- Credit:.*?-->\s*", "", fh.read())  # the credit line is for copies of the file, not for the page
        md_body = re.sub(r"\A\s*# .*\n", "", md)  # the page header carries the title (one h1 per page)
        url = f"{ORIGIN}classes/{c['page']}/"
        urls.append(url)
        title = page_title(c)
        desc = describe(c, md)
        mod = next((m for m in modules if m["id"] == c["module"]), None)
        base = ROOT + "notes/" + enc(c["slug"])
        mtime = os.path.getmtime(os.path.join(site, "notes", c["slug"], "note.md"))
        modified = datetime.date.fromtimestamp(mtime).isoformat()
        modified = max(modified, c["date"])
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Masai Classes", "item": ORIGIN},
                {"@type": "ListItem", "position": 2, "name": "Roadmap", "item": ORIGIN + "roadmap.html"},
                {"@type": "ListItem", "position": 3, "name": f"{label(c)}: {c['topic']}", "item": url}]},
            {"@type": "Article", "@id": url + "#article", "headline": f"{label(c)}: {c['topic']}",
             "description": desc, "url": url, "mainEntityOfPage": url, "image": IMAGE,
             "datePublished": c["date"], "dateModified": modified, "inLanguage": "en",
             "author": {"@id": PERSON}, "publisher": {"@id": PERSON},
             "license": "https://samsm.vercel.app/IITR/LICENSE.txt", "copyrightHolder": {"@id": PERSON}, "creditText": f"Notes by Sameer Shreenivas Mittimani, {url}",
             "copyrightNotice": "Notes by Sameer Shreenivas Mittimani. Please credit the author and link to this page when reusing them.",
             "isPartOf": {"@id": ORIGIN + "#website"},
             "about": "IIT Roorkee x Masai Future-Ready Product Management with Applied AI course"}]}
        e = html.escape
        p, n = (lst[i - 1] if i else None), (lst[i + 1] if i + 1 < len(lst) else None)
        pager = (f'<a href="../{p["page"]}/"><span class="s-disc">{LEFT}</span><span><small>Previous</small><b>{e(p["topic"])}</b></span></a>' if p else "<span></span>") + \
                (f'<a href="../{n["page"]}/"><span><small>Next</small><b>{e(n["topic"])}</b></span><span class="s-disc">{RIGHT}</span></a>' if n else "<span></span>")
        pdf = f'<a class="s-btn s-btn-main go-down" href="{base}/note.pdf">Download PDF</a>' if c["pdf"] else ""
        page = f"""<!doctype html>
<html lang="en" data-root="{ROOT}">
<head><script async src="https://samsm.vercel.app/assets/gtm.js"></script>
{head}<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="article">
<meta property="og:image" content="{IMAGE}">
<meta property="og:site_name" content="Masai Classes">
<meta property="article:published_time" content="{c['date']}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<script src="https://samsm.vercel.app/assets/frame.js" data-site="iitr"></script>
<main>
<div class="wrap">
  <header class="case-hero">{DIAL}<nav aria-label="Breadcrumb"><a class="back-link" href="{ROOT}roadmap.html"><span class="s-disc">{LEFT}</span>Roadmap</a></nav>
    <div class="case-meta"><span>{label(c)}</span><span><time datetime="{c['date']}">{fmt_date(c['date'])}</time></span><span>{mod['name'] if mod else ''}</span></div>
    <h1>{e(c['topic'])}</h1><p class="section-intro">{e(c['detail'])}</p>
    <div class="case-actions">{pdf}<span class="chips">{chips(c)}</span></div>
    <p class="byline">Notes by <a href="https://samsm.vercel.app/">Sameer Shreenivas Mittimani</a></p>
  </header>
  {made_html(c, site)}
  <article class="note" id="note">
{light(render(md_body, base), site, c, "note")}
  </article>
  <nav class="pager" aria-label="Other classes">{pager}</nav>
</div>
</main>
<script src="{ROOT}assets/app.js?v={v}"></script>
<script>runMermaid();</script>
</body>
</html>
"""
        dst = os.path.join(out_dir, c["page"])
        os.makedirs(dst, exist_ok=True)
        with open(os.path.join(dst, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(page)
    return urls
