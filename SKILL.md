---
name: swiss-monochrome-ui
description: >-
  Builds or refactors web apps, dashboards, planners, and tools in 5 curated
  non-slop visual styles (Swiss Monochrome, Editorial Monograph, Swiss Kinetic
  Poster / Neo-Brutalist, Atelier Field-Notes, and Gallery Daylight) and 2
  complexity modes (normal full workspace vs. minimize HCI-first simple mode).
  Use whenever the user asks for a clean, minimal, non-slop, Awwwards-style,
  Linear, editorial serif, brutalist poster, warm paper/notebook, gallery
  daylight, or easy-to-use / minimize-mode web UI — or to audit and redesign
  an existing webpage that looks like AI slop or feels bloated.
---

# Anti-Slop Web UI Builder (5 Styles × 2 Modes)

Build web interfaces with intentional, award-grade visual craft **and** the right level of complexity for the audience — never generic Tailwind/shadcn AI dashboard slop.

## Slash Command Input Handling (`/swiss-monochrome-ui`)

When invoked via `/swiss-monochrome-ui`:
- **Bare `/swiss-monochrome-ui` (no style/mode specified):** Ask 2 quick choices before building — which **mode** (`normal` full workspace vs. `minimize` simple HCI-first) and which **style** (`gallery`, `monochrome`, `editorial`, `brutalist`, or `atelier`).
- **With arguments** (e.g., `/swiss-monochrome-ui gallery minimize build a habit tracker`, `/swiss-monochrome-ui editorial normal`, `/swiss-monochrome-ui audit page.html`): Immediately load the matching reference file(s) and execute the workflow below.

## Step 1: Choose a Complexity Mode (`normal` | `minimize`)

| Mode | Name | Best For | Reference |
|---|---|---|---|
| `normal` *(default for dev/pro tools)* | **Normal Mode (Full)** | Power users needing full tabs, analytics charts, inline editors, keyboard shortcuts, and complete controls | Core rules below |
| `minimize` *(default when simplicity matters)* | **Minimize Mode (HCI-First)** | Everyday / non-technical users: **max 3 plain tabs**, progressive disclosure (`<details>`), plain language, `44px+` full-row targets, **full-width widescreen layout** (never a narrow mobile tube) | [mode-minimize.md](./references/mode-minimize.md) |

## Step 2: Choose a Visual Style Preset (5 Styles)

Any style can be paired with either `normal` or `minimize` mode:

| Style ID | Name | Inspiration | Reference File | Best For |
|---|---|---|---|---|
| `gallery` | **Gallery Daylight** | Awwwards Clean/Minimal SOTD, Apple, Airbnb, Notion calm daylight | [style-gallery.md](./references/style-gallery.md) | Widescreen minimal apps, everyday planners, calm inviting tools (great default with `minimize` mode!) |
| `monochrome` | **Swiss Monochrome** | Linear, Things 3, Notion Calendar, Braun | [tokens.css](./references/tokens.css) | High-precision productivity tools, dev apps, calm carbon dark / paper light dashboards |
| `editorial` | **Editorial Monograph** | Awwwards Editorial Serif SOTD, Kinfolk, Cereal | [style-editorial.md](./references/style-editorial.md) | Study ledgers, reading apps, portfolios, essays, knowledge bases |
| `brutalist` | **Swiss Kinetic Poster** | Awwwards Brutalism & Typography Honors | [style-brutalist.md](./references/style-brutalist.md) | Deadlines, sprint trackers, events, bold creative studios, high-contrast tools |
| `atelier` | **Atelier Field-Notes** | Awwwards Craft / Organic / Analog Stationery | [style-atelier.md](./references/style-atelier.md) | Notebooks, journals, habit trackers, calm long-session planners |

*Always read the chosen style reference (and `mode-minimize.md` when in minimize mode) before writing HTML/CSS.*

## Universal Anti-Slop Rules (All 5 Styles × Both Modes)

1. **No default AI palettes.** Never use muddy Tailwind navy/slate (`#0b0f17`, `#0f172a`, `#151e2e`), glowing sky/indigo/purple buttons (`#38bdf8`, `#6366f1`, `#8b5cf6`), or amorphous mesh gradients.
2. **Real spatial layout, never cramped mobile-tubes or card-box soup.** Use the full widescreen display confidently (`max-width: 1120px–1520px` depending on style) with genuine structure (asymmetric 2-pane split, sidebar workspace, double-rule broadsheet, exposed `1.5px` Swiss grid, or bound notebook with Manila tabs).
3. **Typography with intent.** Strong hierarchy between display headings and readable body/data (`tabular-nums` on clocks, durations, counts). Prefer offline system font stacks when zero-CDN/metered-connection friendly.
4. **Restrained, direct copy.** No hype words (*"Cockpit"*, *"Supercharge"*, *"Pro Dashboard"*), no redundant status pills, no orphan short codes (use `\u00a0`, e.g., `RB\u00a0GF3`).
5. **Responsive & native-control hygiene.**
   - Scope mobile-only buttons with `.btn.mobile-menu-btn { display: none; }` so later `.btn` rules cannot override them on desktop.
   - Hide native number-input spinners (`::-webkit-inner-spin-button`) on compact numeric inputs so 3-digit values never clip.
   - Style native checkboxes with `accent-color` matching the theme (never bright default OS blue).
   - Call `e.stopPropagation()` on inline `<a>` links inside clickable checkbox `<label>` rows so opening a link doesn't toggle the checkbox.
   - Add `overflow-y: hidden;` alongside `overflow-x: auto;` on horizontal tab strips and avoid negative bottom margins inside overflow containers.
   - Sanitize shared `localStorage` strings to prevent nested parentheses or stale formatting across versions.
   - Populate persistent sidebar counters inside the global tab switcher and boot path.

## Workflow

1. **If refactoring an existing UI:** Read [anti-slop-audit.md](./references/anti-slop-audit.md) first and list every concrete slop pattern and layout bug.
2. **Confirm or pick Mode (`normal` / `minimize`) + Style (`gallery` / `monochrome` / `editorial` / `brutalist` / `atelier`)** and read its reference file(s).
3. **Verify static quality & JS syntax:**
   ```bash
   python3 /home/user/.gemini/config/skills/swiss-monochrome-ui/scripts/audit_ui.py <file.html> --style <gallery|monochrome|editorial|brutalist|atelier> --mode <normal|minimize>
   ```
4. **Review real rendered pixels (multiple passes if needed):**
   Capture headless Chromium screenshots at **widescreen (`1600×900`)** and **mobile (`390×844`)** across every primary view, then open and inspect each PNG for:
   - Wasted empty margins / cramped narrow column on widescreen.
   - Wrapping nav underline collisions, double borders, or mobile scrollbars.
   - Clipped numeric inputs, orphan words, double parentheses, or OS-blue checkboxes.
   - Overlapping floating bars, blank sidebar regions on direct `#hash` load, and visual calm.
5. Fix every defect spotted, rebuild, re-run `audit_ui.py`, and re-screenshot affected views before finishing.
