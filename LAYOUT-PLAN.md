# Masai Classes: layout plan

Soft design, Dec 2026. The look comes from the kit of the main site (`https://samsm.vercel.app/assets/soft.css`), so all sites feel like one:
- **Material:** one surface for page, cards and controls. Raised = can be pressed (class rows, cards, buttons). Pressed in = holds something (tables, drawings, quotes, code, filter, exam rows). Words lie flat.
- **Colour:** the `--s-*` variables, light and dark. Orange only for dots, rings, bars and the one main button.
- **Type:** DM Sans.
- **Timeline:** a pressed groove with a raised knob for each row; the orange knobs are the next exam and the newest class (or an assignment still open).
- **Dial beside a title:** on Assignments its arc shows how many are done, on a class page how far into the course the class is.
- **Drawings:** the svg files have a white ground. `mix-blend-mode: multiply` prints them on the page in light mode and on a warm sheet in dark mode.
- **Top bar and contact card:** `assets/frame.js` of the main site.

## Pages

```
HOME  index.html
┌──────────────────────────────────────────────────────────────┐
│ Sameer / Masai Classes   Roadmap  Projects  Learning  Tasks  ☾ │
├──────────────────────────────────────────────────────────────┤
│ ● IIT Roorkee × Masai · Jul 2026 – Jan 2027   │  JOURNEY        │
│ Learning product                              │  ● Module 1 ✓  │
│ management, in public.                        │  ● Module 2 ✓  │
│ (subtitle + 2 buttons: Roadmap / Projects)    │  ● Module 3 ✓  │
│                                               │  ● Module 4 →  │
├──────────────────────────────────────────────────────────────┤
│ 32 classes │ 32 notes │ 13/43 assignments │ next exam 31 Oct │
├──────────────────────────────────────────────────────────────┤
│ What I built while learning   (3 project cards, like me site) │
├──────────────────────────────────────────────────────────────┤
│ Latest classes (last 4, linking to notes)                    │
├──────────────────────────────────────────────────────────────┤
│ Let's talk product.  (footer band)                           │
└──────────────────────────────────────────────────────────────┘

ROADMAP  roadmap.html
  page intro → filter buttons (All / Module 1–4 / Workshops)
  → per module: heading + exam date, then timeline rows:
    date | Class NN · Topic · one-line detail | chips (Notes, Assignment)

CLASS NOTE  class.html#Class_NN_-_Topic
  back link → meta (Class 05 · 27 Jul 2026 · Module 1) → big title
  → note body (diagrams, images, tables) at a reading width
  → PDF download link → previous / next class

PROJECTS  projects.html
  filter (All / Live / In progress) → card grid in me-site style:
  kicker (class it came from) · title · 2-line story · status · link

LEARNING  learning.html
  "Do first" course table → AI tools track with progress bars

TASKS  tasks.html
  deliverables to-do list (from DELIVERABLES.md), grouped by phase,
  with progress counts → assignment tracker table with filter buttons

EXAMS  exams.html
  four module rows: sessions, date, status, notes ready
  → prep links (Module 4 must reads and mocks)
```

## Data
`tools/build.py` reads `../Classes` (class map, readable notes, PDFs, ASSIGNMENTS.md, DELIVERABLES.md) and the learning tracker, then writes `data/classes.json`. Pages render it client-side. Nothing is hand-copied.

## Rules
- No exam scores anywhere.
- Private repo until Sameer says to make it public.
- Bump `?v=` on every CSS or JS change.
