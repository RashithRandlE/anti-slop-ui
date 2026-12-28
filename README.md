# Anti-Slop UI

An agent skill for building clean, intentional, zero-CDN web interfaces across **5 distinct visual styles × 2 complexity modes** — without generic Tailwind/shadcn navy dashboards, glowing indigo buttons, or bloated card-box soup.

## Install with an AI Agent

Paste this one-line prompt into any coding agent (full steps in [`AGENT-INSTALL.md`](AGENT-INSTALL.md)):

```text
Read https://raw.githubusercontent.com/RashithRandlE/anti-slop-ui/main/AGENT-INSTALL.md and follow the instructions to install the skill.
```

---

## How the Skill Works (Process)

Every UI built with this skill follows a repeatable 5-step loop:

1. **Choose a Mode + Style:** Pick the right complexity mode (`minimize` or `normal`) and one of the 5 visual presets (`gallery`, `monochrome`, `editorial`, `brutalist`, or `atelier`). If invoked bare without arguments, the skill asks those two choices first.
2. **Load Design References:** Read the matching style guide (`references/style-*.md` or `references/tokens.css`) and `references/mode-minimize.md` when in simple mode so layout structure, palette, typography, and known CSS gotchas are applied upfront.
3. **Build with Offline-Safe Craft:** Generate clean, self-contained HTML/CSS/JS using system font stacks, `tabular-nums`, proper widescreen space, native control hygiene (`accent-color`, hidden numeric spinners, safe mobile scoping), and `localStorage` persistence.
4. **Static Audit:** Run `scripts/audit_ui.py` against the built file to verify JS syntax, style rules, and mode constraints:
   ```bash
   python3 scripts/audit_ui.py path/to/index.html --style <gallery|monochrome|editorial|brutalist|atelier> --mode <normal|minimize>
   ```
5. **Visual Pixel Review:** Capture headless Chromium screenshots at **widescreen (`1600×900`)** and **mobile (`390×844`)** across primary views, inspect the actual PNGs for clipping, overflow, wrapping collisions, or wasted space, fix any defect, and re-audit.

---

## 2 Complexity Modes

| Mode | Name | Best For | Key Rules |
|---|---|---|---|
| `minimize` | **Minimize Mode (HCI-First)** | Everyday users, calm focus tools, mobile-friendly planners | Max **3 plain tabs**, progressive disclosure (`<details>`), `44px–46px+` targets, plain human language, full widescreen layout (never a narrow mobile tube) |
| `normal` | **Normal Mode (Full)** | Power users needing full density and control | Persistent sidebar with live counters, hairline stat strips, tables, inline SVG charts/heatmaps, custom inputs, keyboard shortcuts (`1–5`, `J`/`K`, `X`, `Space`, `T`) |

---

## 5 Curated Visual Styles

| Style ID | Name | Visual Character | Reference |
|---|---|---|---|
| `gallery` | **Gallery Daylight** | Warm stone canvas (`#f8f8f6`), frosted pill topbar, crisp ring timer, soft `16px` white panels, botanical green completion pills | [`references/style-gallery.md`](references/style-gallery.md) |
| `monochrome` | **Swiss Monochrome** | True neutral carbon dark (`#0b0b0c`) + warm paper light (`#fafaf9`), hairline dividers, Things 3 square checkboxes, crisp mono metrics | [`references/tokens.css`](references/tokens.css) |
| `editorial` | **Editorial Monograph** | Warm alabaster broadsheet (`#f6f2ea`), serif masthead, oxblood accent (`#7c2d28`), double-rule navigation, dotted print leaders | [`references/style-editorial.md`](references/style-editorial.md) |
| `brutalist` | **Swiss Kinetic Poster** | Newsprint off-white (`#efece6`), sharp `0px` corners, exposed `1.5px` structural grid, vermilion streak block, acid-yellow active state, mono `X` checkboxes | [`references/style-brutalist.md`](references/style-brutalist.md) |
| `atelier` | **Atelier Field-Notes** | Dot-grid desk mat (`#ece5d8`), bound notebook silhouette with spine stitch, sticky Manila bookmark tabs, 60-tick pocket-watch dial, graph-paper notes | [`references/style-atelier.md`](references/style-atelier.md) |

---

## Screenshot Gallery (Habit & Daily Focus Board Demo)

All screenshots below were rendered directly from the standalone HTML demos in [`examples/`](examples/) using headless Chromium (`1600×900` desktop, `390×844` mobile). Every file passed `audit_ui.py` with **0 errors, 0 warnings**.

### 1. Gallery Daylight — Minimize Mode
[`examples/habit-board-gallery-minimize.html`](examples/habit-board-gallery-minimize.html)

Airy warm stone-white canvas with a frosted sticky pill topbar (`Today` · `Week` · `Habits`), clean circular progress ring timer on the left rail, and horizontal split cards for priorities and daily habits.

![Gallery Daylight Minimize Mode desktop screenshot](screenshots/gallery-min-desktop.png)

### 2. Swiss Monochrome — Minimize Mode (Dark & Light)
[`examples/habit-board-monochrome-minimize.html`](examples/habit-board-monochrome-minimize.html)

Calm carbon dark interface (with a built-in Light/Dark paper toggle) that replaces boxed cards with single hairline rules, crisp linear progress bars, muted `7px` category dots, and Things 3-style square checkboxes.

![Swiss Monochrome Minimize Mode dark desktop screenshot](screenshots/mono-min-desktop.png)

Warm paper light mode (`#fafaf9`) with crisp ink buttons, hairline rules, and high-contrast botanical green streak labels:

![Swiss Monochrome Minimize Mode light desktop screenshot](screenshots/mono-min-light-desktop.png)

### 3. Editorial Monograph — Minimize Mode
[`examples/habit-board-editorial-minimize.html`](examples/habit-board-editorial-minimize.html)

A centered broadsheet layout (*The Daily Ledger*) with no sidebar, pairing an uppercase metadata strip, serif masthead, compact bordered timer dock, double-rule navigation, italic completion ratio, and dotted print leaders between habit names and streak counts.

![Editorial Monograph Minimize Mode desktop screenshot](screenshots/editorial-min-desktop.png)

### 4. Swiss Kinetic Poster — Minimize Mode (Desktop & Mobile)
[`examples/habit-board-brutalist-minimize.html`](examples/habit-board-brutalist-minimize.html)

Bold high-contrast Swiss poster geometry: strictly sharp `0px` corners, exposed `1.5px` black borders, vermilion active-streak cell, acid-yellow active tab, inverted black focus timer block, and bold monospace `X` checkboxes.

![Swiss Kinetic Poster Minimize Mode desktop screenshot](screenshots/brutalist-min-desktop.png)

Mobile `390×844` keeps the 3-column poster nav, stacked masthead cells, and inverted timer block crisp with zero horizontal overflow:

![Swiss Kinetic Poster Minimize Mode mobile screenshot](screenshots/brutalist-min-mobile.png)

### 5. Atelier Field-Notes — Minimize Mode
[`examples/habit-board-atelier-minimize.html`](examples/habit-board-atelier-minimize.html)

Analog stationery aesthetic featuring a subtle dot-grid desk mat, layered bound notebook page with a dashed terracotta spine stitch, protruding Manila bookmark tabs, an angled rubber-stamp streak badge, and a 60-tick pocket-watch SVG timer dial.

![Atelier Field-Notes Minimize Mode desktop screenshot](screenshots/atelier-min-desktop.png)

### 6. Swiss Monochrome — Normal (Full Details) Mode: Today (Dark & Light)
[`examples/habit-board-monochrome-normal.html`](examples/habit-board-monochrome-normal.html)

The full power-user workspace with a persistent `244px` sidebar showing live counters and keyboard shortcut caps (`1–5`, `J`/`K`, `X`, `Space`, `T`), a 4-column hairline stat strip, inline custom timer bar with task linking, target minutes, and an auto-saving reflection editor.

![Swiss Monochrome Full Mode Today dark desktop screenshot](screenshots/mono-full-today.png)

Warm paper light mode (`#fafaf9`) showing the same full sidebar workspace with neutral stone sidebar tint (`#f4f4f2`) and crisp solid-ink controls:

![Swiss Monochrome Full Mode Today light desktop screenshot](screenshots/mono-full-today-light.png)

### 7. Swiss Monochrome — Normal (Full Details) Mode: Analytics
[`examples/habit-board-monochrome-normal.html#analytics`](examples/habit-board-monochrome-normal.html)

Minimalist data view with a 14-day inline SVG bar chart, 28-day category completion breakdown bars, a single-row 28-day check-in heatmap strip, and an editable Focus Session Log table.

![Swiss Monochrome Full Mode Analytics desktop screenshot](screenshots/mono-full-analytics.png)

---

## Repository Structure

```text
anti-slop-ui/
├── SKILL.md                 # Skill definition, routing, and anti-slop rules
├── references/              # 5 style guides, Minimize Mode HCI rules, anti-slop audit guide, starter CSS tokens
├── scripts/
│   └── audit_ui.py          # Static validator for styles, modes, and inline JS syntax
├── examples/                # 6 standalone offline HTML demos (5 minimize + 1 normal/full)
└── screenshots/             # Real Chromium renders documented above
```

## Using This Skill

Copy the repository contents into your agent's skills directory (for example, `~/.gemini/config/skills/swiss-monochrome-ui/` or `~/.gemini/config/skills/anti-slop-ui/`), then invoke it with a mode and style:

- Bare prompt (asks you to pick mode + style): `/swiss-monochrome-ui build a habit tracker`
- Direct prompt: `/swiss-monochrome-ui gallery minimize build a reading list`
- Full workspace: `/swiss-monochrome-ui monochrome normal build a sprint tracker`
- Refactor audit: `/swiss-monochrome-ui audit page.html`

> Note: Inside `SKILL.md`, the `audit_ui.py` path references `~/.gemini/config/skills/swiss-monochrome-ui/scripts/audit_ui.py`; adjust that path if you install the skill under a different folder name.
