"""Write the site's HTML pages from small templates, so every page shares one <head>.
Usage: python -I tools/pages.py   (then python -I tools/build.py for data)"""
import os

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEAD = open(os.path.join(SITE, "tools", "head.html"), encoding="utf-8").read()
V = "11"
TABS = '<script defer src="https://samsm.vercel.app/assets/soft.js?v=56"></script>'  # the sliding tabs

# SEO (audit 6 Dec 2026): public address, titles and descriptions per page
ORIGIN = "https://samsm.vercel.app/IITR/"
META = {
    "index.html": ("AI Product Management, IIT Roorkee and Masai | Sameer Mittimani",
                   "Class-by-class notes, assignments and projects from the IIT Roorkee x Masai Future-Ready PM with Applied AI course, by Sameer Mittimani."),
    "projects.html": ("Projects Built While Learning PM | Masai Classes",
                      "Projects from the Masai x IIT Roorkee PM course: cercit credit appraisal, UPI Recover PRD, exam prep site, Copilot-built games and more."),
    "learning.html": ("PM Skills and the Work Behind Each | Masai Classes",
                      "What Sameer Mittimani can do as a product manager: user research, market sizing, PRDs, metrics and AI products, each with the work that shows it."),
    "tasks.html": ("PM Course Assignments, With the Work | Masai Classes",
                   "Every assignment from the Masai x IIT Roorkee AI product management course, from the first class to the last, with a link to the finished work."),
    "roadmap.html": ("Course Roadmap: Every Class and Workshop | Masai Classes",
                     "Every class and workshop in the Masai x IIT Roorkee PM course, grouped by module, each with a readable note and PDF."),
}
LD = open(os.path.join(SITE, "tools", "schema-home.jsonld"), encoding="utf-8").read().strip()

def seo(name, title):
    title, desc = META.get(name, (title, ""))
    url = ORIGIN + ("" if name == "index.html" else name)
    tags = f'<title>{title}</title>\n'
    if desc:
        tags += f'<meta name="description" content="{desc}">\n<meta property="og:description" content="{desc}">\n'
    if name == "class.html":  # only forwards old links to classes/<page>/: keep it out of search
        tags += '<meta name="robots" content="noindex, follow">\n'
    else:
        tags += f'<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">\n'
    tags += f'<meta property="og:title" content="{title}">\n<meta property="og:type" content="website">\n<meta property="og:image" content="https://samsm.vercel.app/assets/images/iitr.jpg">\n'
    if name == "index.html":
        tags += f'<script type="application/ld+json">{LD}</script>\n'
    return tags

def page(name, title, body, script, libs=""):
    html = f"""<!doctype html>
<html lang="en">
<head><script async src="https://samsm.vercel.app/assets/gtm.js?v=56"></script>
{HEAD}{seo(name, title)}
{libs}
</head>
<body>
<script src="https://samsm.vercel.app/assets/frame.js?v=56" data-site="iitr"></script>
<main>
{body}
</main>
<script src="assets/app.js?v={V}"></script>
<script>
{script}
</script>
</body>
</html>
"""
    open(os.path.join(SITE, name), "w", encoding="utf-8").write(html)

# ---------- home ----------
page("index.html", "Masai Classes", """
<section class="hero wrap"><div class="s-card s-card-xl hero-card">
  <div class="hero-copy">
    <span class="eyebrow"><span class="live-dot"></span>Future-Ready PM with Applied AI · July 2026 to January 2027</span>
    <h1>AI product management, <em>with IIT Roorkee and Masai.</em></h1>
    <p class="hero-subtitle">Every class, what I took from it, and what I built with it.</p>
    <p class="hero-intro">I work in vehicle finance and I'm moving into product. This is my course roadmap: 43 class sessions and 6 workshops, a short note with drawings for each, the assignments I've finished and the projects they turned into.</p>
    <div class="hero-actions"><a class="s-btn s-btn-main" href="roadmap.html">See every class</a><a class="s-btn" href="projects.html">What I built</a></div>
  </div>
  <aside class="hero-journey" aria-label="Course modules">
    <p class="journey-title">Course journey</p>
    <ol class="journey-list" id="journey"></ol>
  </aside>
</div></section>
<section class="section wrap">
  <div class="section-heading"><div><span class="eyebrow">Latest</span><h2>Most recent classes</h2></div><a class="s-btn" href="roadmap.html">Full roadmap</a></div>
  <ol class="rail" id="latest"></ol>
</section>
<section class="wrap"><div class="s-card stats" id="stats"></div></section>
<section class="section wrap">
  <div class="section-heading"><div><span class="eyebrow">Hands-on</span><h2>What I built while learning</h2></div><a class="s-btn" href="projects.html">All projects</a></div>
  <div class="card-grid" id="featured"></div>
</section>
""", """
loadData().then(({ modules, classes }) => {
  const t = today();
  document.getElementById('journey').innerHTML = modules.map(m => {
    const done = m.exam < t;
    return `<li class="${done ? '' : 'upcoming'}"><time>${shortDate(m.exam)}</time><div><strong>${m.name}${done ? '' : ' · next'}</strong><span>${m.label}</span></div></li>`;
  }).join('');
  const notes = classes.filter(c => c.notes).length;
  const cnt = { Done: 0, Partly: 0, 'Not started': 0 };
  classes.forEach(c => Object.entries(c.assignmentCounts).forEach(([k, v]) => cnt[k] += v));
  const total = cnt.Done + cnt.Partly + cnt['Not started'];
  const next = modules.find(m => m.exam >= t);
  document.getElementById('stats').innerHTML = [
    [classes.length, 'classes and workshops', 1],
    [notes, 'readable notes with PDFs', notes / classes.length],
    [`${cnt.Done}/${total}`, 'assignments done', cnt.Done / total],
    [next ? shortDate(next.exam) : 'Done', next ? next.final ? 'final exam' : `next exam · ${next.name}` : 'all exams taken', 0]
  ].map(([b, s, p]) => `<div class="stat"><b>${b}</b><span>${s}</span>${p ? `<div class="bar"><i style="width:${Math.round(p * 100)}%"></i></div>` : ''}</div>`).join('');
  document.getElementById('latest').innerHTML = classes.filter(c => c.notes).slice(-4).map((c, i, l) =>
    `<li${i === l.length - 1 ? ' class="now"' : ''}><a class="row" href="${classHref(c)}"><time>${fmtDate(c.date)}</time><div><div class="k">${classLabel(c)}</div><div class="t">${esc(c.topic)}</div><div class="d">${esc(c.detail)}</div></div><div class="chips">${chips(c)}</div></a></li>`).join('');
});
getJSON('data/projects.json').then(ps => {
  document.getElementById('featured').innerHTML = ps.filter(p => p.featured).map(cardHTML).join('');
});
function cardHTML(p) {
  return `<article class="s-card card"><div class="visual"><div><b>${esc(p.short)}</b>${esc(p.visual)}</div></div><div class="kicker"><span>${esc(p.from)}</span><span>${esc(p.status)}</span></div><h3>${esc(p.title)}</h3><p>${esc(p.story)}</p>${p.url ? `<a class="s-btn go-out" href="${p.url}">${esc(p.linkText)}</a>` : '<span class="count">Local only, not published yet</span>'}</article>`;
}
""")

# ---------- roadmap ----------
page("roadmap.html", "Roadmap · Masai Classes", """
<section class="page-intro wrap"><div class="s-dial intro-dial" aria-hidden="true"><div class="s-dial-disc"><svg viewBox="0 0 24 24"><path d="M6 21V4M6 5h11.5L15 9l2.5 4H6"/></svg></div><svg class="s-dial-arc" viewBox="0 0 160 160" focusable="false"><circle cx="80" cy="80" r="69" pathLength="100"/></svg></div><span class="eyebrow">Roadmap</span><h1>Every class, from first to last.</h1>
  <p class="lede">Grouped by the module each exam covers. Class numbers are the portal's Academic Session numbers. Each class has a short note with drawings, corrections, a self-test and a PDF.</p></section>
<div class="wrap"><div class="controls"><div class="s-seg filter-buttons" id="f" data-seg>
  <button data-f="all" aria-pressed="true">All</button><button data-f="1" aria-pressed="false">Module 1</button><button data-f="2" aria-pressed="false">Module 2</button>
  <button data-f="3" aria-pressed="false">Module 3</button><button data-f="4" aria-pressed="false">Module 4</button><button data-f="5" aria-pressed="false">Module 5</button><button data-f="6" aria-pressed="false">Module 6</button><button data-f="w" aria-pressed="false">Workshops</button></div>
  <span class="count" id="count"></span></div>
<div id="roadmap"></div></div>
""", """
const PRACTICE = { 1: ME + 'masai-pm-mock-eval/', 4: ME + 'pm-module4-prep/' };
loadData().then(({ modules, classes }) => {
  const box = document.getElementById('roadmap');
  const next = modules.find(m => m.exam >= today()), last = classes[classes.length - 1]; // the two orange knobs
  const draw = f => {
    let shown = 0;
    box.innerHTML = modules.filter(m => f === 'all' || f === 'w' || String(m.id) === f).map(m => {
      const list = classes.filter(c => c.module === m.id && (f !== 'w' || c.workshop));
      shown += list.length;
      if (!list.length) return '';
      const rows = list.map(c => `<li${c === last ? ' class="now"' : ''}><a class="row" href="${classHref(c)}"><time>${fmtDate(c.date)}</time><div><div class="k">${classLabel(c)}</div><div class="t">${esc(c.topic)}</div><div class="d">${esc(c.detail)}</div></div><div class="chips">${chips(c)}</div></a></li>`).join('');
      const exam = f === 'w' ? '' : `<li class="exam${m === next ? ' now' : ''}"><div class="row"><time>${fmtDate(m.exam)}</time><div><div class="k">Exam</div><div class="t">${m.final ? 'Final exam' : `${m.name} evaluation`}</div><div class="d">${m.final ? 'After Module 6' : '90 minutes · objective + subjective · 10% weightage'}${PRACTICE[m.id] ? ` · <a class="text-link" href="${PRACTICE[m.id]}">Practice paper</a>` : ''}</div></div><div class="chips"><span class="chip ${m.exam < today() ? 'good' : 'todo'}">${m.exam < today() ? 'Taken' : 'Upcoming'}</span></div></div></li>`;
      return `<section class="module"><div class="module-head"><h2>${m.name}</h2><span class="meta">${m.label}</span></div><ol class="rail">${rows}${exam}</ol></section>`;
    }).join('');
    document.getElementById('count').textContent = `${shown} ${shown === 1 ? 'class' : 'classes'}`;
  };
  filters(document.getElementById('f'), draw);
  draw('all');
});
""", TABS)

# ---------- old class address ----------
# Each class now has its own static page (classes/<page>/, built by tools/build.py). Old links
# class.html#<class> forward there; the part after # never reaches the server, so this is done in the page.
page("class.html", "Class note · Masai Classes", """
<div class="wrap">
  <header class="case-hero"><a class="back-link" href="roadmap.html"><span class="s-disc"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 12H4M10 6l-6 6 6 6"/></svg></span>Roadmap</a></header>
  <article class="note" id="note"><p>Opening the class note… If nothing happens, pick the class from the <a href="roadmap.html">roadmap</a>.</p></article>
</div>
""", """
loadData().then(({ classes }) => {
  const want = decodeURIComponent(location.hash.slice(1).replace(/_/g, ' '));
  const c = classes.find(x => x.slug === want && x.page);
  location.replace(c ? classHref(c) : 'roadmap.html');
}).catch(() => location.replace('roadmap.html'));
""")

# ---------- projects ----------
page("projects.html", "Projects · Masai Classes", """
<section class="page-intro wrap"><div class="s-dial intro-dial" aria-hidden="true"><div class="s-dial-disc"><svg viewBox="0 0 24 24"><path d="M12 3l8 4.5v9L12 21l-8-4.5v-9L12 3zM4 7.5l8 4.5 8-4.5M12 12v9"/></svg></div><svg class="s-dial-arc" viewBox="0 0 160 160" focusable="false"><circle cx="80" cy="80" r="69" pathLength="100"/></svg></div><span class="eyebrow">Hands-on</span><h1>What I built while learning.</h1>
  <p class="lede">Each project started as a class exercise and grew into something real. The kicker on each card names the class it came from.</p></section>
<div class="wrap"><div class="controls"><div class="s-seg filter-buttons" id="f" data-seg hidden>
  <button data-f="all" aria-pressed="true">All</button><button data-f="Live" aria-pressed="false">Live</button><button data-f="Local" aria-pressed="false">Not published yet</button></div>
  <span class="count" id="count"></span></div>
<section class="section"><div class="card-grid" id="grid"></div></section></div>
""", """
getJSON('data/projects.json').then(ps => {
  const card = p => `<article class="s-card card"><div class="visual"><div><b>${esc(p.short)}</b>${esc(p.visual)}</div></div><div class="kicker"><span>${esc(p.from)}</span><span>${esc(p.status)}</span></div><h2>${esc(p.title)}</h2><p>${esc(p.story)}</p>${p.url ? `<a class="s-btn go-out" href="${p.url}">${esc(p.linkText)}</a>` : '<span class="count">Local only, not published yet</span>'}</article>`;
  const draw = f => { const l = ps.filter(p => f === 'all' || p.status === f); document.getElementById('grid').innerHTML = l.map(card).join(''); document.getElementById('count').textContent = `${l.length} projects`; };
  document.getElementById('f').hidden = ps.every(p => p.status === 'Live');
  filters(document.getElementById('f'), draw); draw('all');
});
""", TABS)

# ---------- learning: skills, each with the work that shows it ----------
page("learning.html", "Learning · Masai Classes", """
<section class="page-intro wrap"><div class="s-dial intro-dial" aria-hidden="true"><div class="s-dial-disc"><svg viewBox="0 0 24 24"><path d="M9.5 18h5M10.5 21h3M12 3a6 6 0 0 0-3.6 10.8c.7.6 1.1 1.3 1.1 2.2h5c0-.9.4-1.6 1.1-2.2A6 6 0 0 0 12 3z"/></svg></div><svg class="s-dial-arc" viewBox="0 0 160 160" focusable="false"><circle cx="80" cy="80" r="69" pathLength="100"/></svg></div><span class="eyebrow">Learning</span><h1>What I can do, and the work behind it.</h1>
  <p class="lede">Pick a skill. Each one opens the class where I used it, with the finished work at the top.</p>
  <div class="hero-actions"><a class="s-btn s-btn-main" href="projects.html">See what I built</a></div></section>
<div class="wrap skills">
<section class="skill"><h2>Understand users</h2><ul><li><a href="classes/class-03-research-methods/"><b>Write a survey that people can answer</b><span>Google Maps, emergency routing</span></a></li><li><a href="classes/class-04-user-interviews/"><b>Find the bias in interview questions</b><span>Ten questions about Zepto, fixed</span></a></li><li><a href="classes/class-05-research-synthesis-and-personas/"><b>Build personas from real complaints</b><span>slice, 239 unhappy App Store reviews</span></a></li><li><a href="classes/class-08-design-thinking/"><b>Redesign a slow process</b><span>Collecting papers for a car loan</span></a></li></ul></section>
<section class="skill"><h2>Pick the right bet</h2><ul><li><a href="classes/class-06-competitive-teardown/"><b>Compare competitors</b><span>Rapido against four ride apps</span></a></li><li><a href="classes/class-15-market-analysis-and-positioning/"><b>Size a market</b><span>Spotify in India</span></a></li><li><a href="classes/class-17-pricing-and-business-models/"><b>Set prices</b><span>AI career coach, three plans</span></a></li><li><a href="classes/class-41-gtm-strategy-for-ai-products/"><b>Price an AI product</b><span>cercit, with a flyer</span></a></li><li><a href="classes/class-18-gtm-strategy/"><b>Plan a launch</b><span>cercit, first 30 days</span></a></li><li><a href="classes/class-21-product-strategy-and-llm-types/"><b>Question a strategy</b><span>PhonePe</span></a></li></ul></section>
<section class="skill"><h2>Write it and plan it</h2><ul><li><a href="classes/workshop-2026-09-27-prd-writing/"><b>Write a PRD</b><span>UPI Recover, from problem to stories</span></a></li><li><a href="classes/workshop-2026-10-04-sprint-planning/"><b>Plan a sprint</b><span>Stories, sizes and a board</span></a></li><li><a href="classes/class-26-metrics-and-prioritisation/"><b>Choose what to build first</b><span>Six cercit features, ranked twice</span></a></li></ul></section>
<section class="skill"><h2>Measure it</h2><ul><li><a href="classes/class-16-mixpanel-funnels-and-retention/"><b>Find where people leave</b><span>Quick Mart funnel</span></a></li><li><a href="classes/class-19-growth-loops-and-lifecycle/"><b>Design an A/B test</b><span>PhonePe</span></a></li><li><a href="classes/class-39-experimentation-design-and-ab-testing/"><b>Read an A/B test</b><span>Quick Mart checkout</span></a></li></ul></section>
<section class="skill"><h2>Build with AI</h2><ul><li><a href="classes/workshop-2026-10-17-llm-selection/"><b>Choose a model for the job</b><span>ZestCart, three prompts tested</span></a></li><li><a href="classes/class-25-ai-strategy-and-responsible-ai/"><b>Check cost and safety</b><span>cercit, model choice and red team</span></a></li><li><a href="classes/class-24-reimagining-products-with-ai/"><b>Test prompts</b><span>Three work prompts</span></a></li><li><a href="classes/workshop-2026-11-29-ai-evaluations-and-golden-sets/"><b>Test an AI's answers</b><span>Ten golden tests for a loan bot</span></a></li><li><a href="classes/class-34-ai-product-strategy-and-hugging-face/"><b>Redesign an app around AI</b><span>PRD for mParivahan</span></a></li><li><a href="classes/class-28-ai-driven-ux/"><b>Review an AI product's design</b><span>NotebookLM on 8 principles</span></a></li><li><a href="https://samsm.vercel.app/projects/samsmind.html"><b>Answer from my own papers (RAG)</b><span>The chat on this site</span></a></li></ul></section>
<section class="skill"><h2>Next on my list</h2><ul class="plain-list">
<li><a href="https://www.deeplearning.ai/courses/evaluating-ai-agents"><b>Evaluating AI Agents</b><span>DeepLearning.AI. How to test an AI product.</span></a></li>
<li><a href="https://www.coursera.org/learn/build-ai-agents-n8n"><b>Build AI Agents with n8n</b><span>Coursera. Automations that take a decision.</span></a></li>
<li><a href="https://www.deeplearning.ai/courses/a2a-the-agent2agent-protocol"><b>A2A: the Agent2Agent protocol</b><span>DeepLearning.AI. How agents talk to each other.</span></a></li>
</ul></section>
</div>
""", "")

# ---------- assignments ----------
page("tasks.html", "Assignments · Masai Classes", """
<section class="page-intro wrap"><div class="s-dial intro-dial is-measure" style="--done:0" aria-hidden="true"><div class="s-dial-disc"><svg viewBox="0 0 24 24" class="is-tick"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div><svg class="s-dial-arc" viewBox="0 0 160 160" focusable="false"><circle cx="80" cy="80" r="69" pathLength="100"/></svg></div><span class="eyebrow">Assignments</span><h1>What each class asked for, and what I made.</h1>
  <p class="lede" id="sum">From the first class to the last. Open one to see the work.</p></section>
<div class="wrap"><ol class="rail" id="list"></ol></div>
""", """
getJSON('data/assignments.json').then(list => {
  const done = list.filter(a => a.status === 'Done').length;
  document.getElementById('sum').textContent = `${done} of ${list.length} done. From the first class to the last. Open one to see the work.`;
  document.querySelector('.intro-dial').style.setProperty('--done', done / list.length * 100);
  document.getElementById('list').innerHTML = [...list].sort((a, b) => a.date < b.date ? -1 : a.date > b.date ? 1 : 0).map(a => `<li${a.status === 'Done' ? '' : ' class="now"'}><a class="row" href="${a.url}"><time>${fmtDate(a.date)}</time><div><div class="k">${esc(a.label)}</div><div class="t">${esc(a.text)}</div><div class="d">${esc(a.topic)}</div></div><div class="chips"><span class="chip ${a.status === 'Done' ? 'good' : 'part'}">${a.status === 'Done' ? 'Done' : 'In progress'}</span></div></a></li>`).join('');
});
""")
print("pages written")
