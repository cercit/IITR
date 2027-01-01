# Masai Classes

Course roadmap and tracker for the Future-Ready Product Management with Applied AI course (IIT Roorkee × Masai, Jul 2026 – Jan 2027). Styled with the soft kit of samsm.vercel.app (`assets/soft.css`): same surface, shadows, font, header and theme key.

Pages: `index.html` (home), `roadmap.html`, `projects.html`, `learning.html`, `tasks.html`, and one static page per class note at `classes/<page>/` (e.g. `classes/class-26-metrics-and-prioritisation/`). Old `class.html#<class>` links forward to the static page.

Update:
- `python -I tools/pages.py` writes the HTML pages (templates live there; shared head in `tools/head.html`)
- `python -I tools/build.py` refreshes `data/` and `notes/` from `../Classes` (notes, PDFs, ASSIGNMENTS.md, DELIVERABLES.md) and writes the static class pages (`tools/classpages.py`; full URL list in `data/class-urls.txt`). Needs the Python packages `markdown` and `pillow`. Class photos above 150 KB get a small copy in `assets/previews/` (made again on every build); the links open the originals.
- Projects list: `data/projects.json`
- Bump `?v=` in `tools/pages.py` and `tools/head.html` after any CSS or JS change.

Layout plan: `LAYOUT-PLAN.md`.

## Licence

Notes, drawings and project work by Sameer Shreenivas Mittimani. Share them with credit and a link; see [LICENSE.txt](LICENSE.txt).
