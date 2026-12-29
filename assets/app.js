// Data loading and markdown rendering. The top bar, theme button and contact band come from samsm.vercel.app/assets/frame.js.
const ME = 'https://samsm.vercel.app/';
// pages in classes/<page>/ set data-root="../../" so shared links still reach the site root
const ROOT = document.documentElement.dataset.root || '';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const isISO = s => /^\d{4}-\d{2}-\d{2}$/.test(s);
const fmtDate = iso => !isISO(iso) ? 'Date TBC' : new Date(iso + 'T00:00:00').toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
const shortDate = iso => !isISO(iso) ? 'TBC' : new Date(iso + 'T00:00:00').toLocaleDateString('en-IN', { day: 'numeric', month: 'short' });
const today = () => new Date().toISOString().slice(0, 10);
const classLabel = c => c.workshop ? 'Workshop' : 'Class ' + String(c.num).padStart(2, '0');
// static page per class note (built by tools/classpages.py); classes without notes keep the old address
const classHref = c => c.page ? ROOT + 'classes/' + c.page + '/' : ROOT + 'class.html#' + encodeURIComponent(c.slug).replace(/%20/g, '_');

// mermaid drawings are coloured once, so a new theme needs a fresh page
new MutationObserver(() => { if (window.mermaid && document.querySelector('.mermaid')) location.reload(); })
  .observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });

async function getJSON(p) { const r = await fetch(p, { cache: 'no-cache' }); if (!r.ok) throw new Error(p); return r.json(); }
const loadData = () => getJSON(ROOT + 'data/classes.json');

function chips(c) {
  const a = { done: ['good', 'Assignment done'], partly: ['part', 'Assignment partly'], open: ['todo', 'Assignment to do'], none: ['muted', 'No assignment'] }[c.assignment] || ['muted', 'No assignment'];
  return `<span class="chip ${c.notes ? 'good' : 'muted'}">${c.notes ? 'Notes' : 'Notes pending'}</span><span class="chip ${a[0]}">${a[1]}</span>`;
}

function renderMarkdown(md, base) {
  const r = new marked.Renderer(), code = r.code.bind(r);
  r.code = (t, lang, e) => { if (typeof t === 'object') { lang = t.lang; t = t.text; } return lang === 'mermaid' ? `<pre class="mermaid">${esc(t)}</pre>` : code(t, lang, e); };
  let html = marked.parse(md, { renderer: r });
  if (base) html = html.replace(/(<img[^>]+src=")(?!https?:|data:|\/)([^"]+)"/g, (m, a, s) => `${a}${base}/${s}"`);
  return html;
}

// the drawing program (740 KB) is fetched only when a drawing is on the page
function runMermaid() {
  if (!document.querySelector('.mermaid')) return;
  if (!window.mermaid) {
    if (document.getElementById('mermaid-js')) return;
    const s = document.createElement('script'); s.id = 'mermaid-js'; s.src = 'https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js'; s.onload = runMermaid;
    document.head.append(s); return;
  }
  const dark = document.documentElement.dataset.theme !== 'light';
  mermaid.initialize({ startOnLoad: false, theme: dark ? 'dark' : 'neutral', securityLevel: 'strict', fontFamily: 'DM Sans, Arial, sans-serif' });
  mermaid.run({ querySelector: '.mermaid' }).catch(() => {});
}

function filters(el, onChange) {
  el.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    el.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
    onChange(b.dataset.f);
  });
}


// Credit on copy: nothing shows on the page, but text copied from it carries the author and the link.
// Short selections, code, diagrams and form fields are left alone so they paste clean.
document.addEventListener('copy', e => {
  const sel = getSelection(), text = String(sel);
  if (!e.clipboardData || e.defaultPrevented || !sel.rangeCount || text.trim().length < 80) return;
  const range = sel.getRangeAt(0), node = range.commonAncestorContainer;
  const el = node.nodeType === 1 ? node : node.parentElement;
  if (el.closest('pre, code, input, textarea, [contenteditable]')) return;
  const link = document.querySelector('link[rel="canonical"]')?.href || location.href.split('#')[0];
  const box = document.createElement('div');
  box.append(range.cloneContents());
  box.querySelectorAll('script, style').forEach(x => x.remove());
  box.querySelectorAll('a[href]').forEach(a => { a.href = a.href; });
  box.querySelectorAll('img[src]').forEach(i => { i.src = i.src; });
  const p = document.createElement('p'), a = document.createElement('a');
  a.href = link; a.textContent = link;
  p.append('Source: notes by Sameer Shreenivas Mittimani, ', a);
  box.append(p);
  e.clipboardData.setData('text/plain', `${text}\n\nSource: notes by Sameer Shreenivas Mittimani, ${link}`);
  e.clipboardData.setData('text/html', box.innerHTML);
  e.preventDefault();
});
