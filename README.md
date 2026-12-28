# Anti-Slop UI

Build clean, calm web pages with your AI coding agent — **5 visual styles** and **2 layouts**, with zero generic "AI dashboard" look.

## Quick Install

Copy and paste this one line into your AI agent:

```text
Read https://raw.githubusercontent.com/RashithRandlE/anti-slop-ui/main/AGENT-INSTALL.md and follow the instructions to install the skill.
```

Then ask your agent to build something:

- `"Build a habit tracker"` — it asks which layout and style you want.
- `"Build a reading list in Gallery, Simple mode"` — builds it right away.

---

## Pick a Layout

- **Simple (`minimize`)** — Best for everyday use. Only 3 plain tabs, big clickable rows, and extra options tucked away until you click *Show*.
- **Full (`normal`)** — Best when you want everything visible: sidebar counters, charts, tables, custom inputs, and keyboard shortcuts.

---

## Pick a Style

All 5 previews below show the **Habit & Focus Board** in **Simple** (`minimize`) mode.

### 1. Gallery Daylight
Warm white, soft rounded panels, calm green checkmarks, and generous breathing room.

![Gallery Daylight preview](screenshots/gallery-min-desktop.png)

### 2. Swiss Monochrome
Quiet dark mode (with a Light mode toggle), thin clean lines, and sharp square checkboxes.

![Swiss Monochrome preview](screenshots/mono-min-desktop.png)

### 3. Editorial Monograph
Feels like a printed magazine — classic serif titles, oxblood red accents, and dotted lines.

![Editorial Monograph preview](screenshots/editorial-min-desktop.png)

### 4. Swiss Kinetic Poster
Bold poster style with crisp square corners, strong black borders, bright red streaks, and acid-yellow highlights.

![Swiss Kinetic Poster preview](screenshots/brutalist-min-desktop.png)

### 5. Atelier Field-Notes
Feels like a warm paper notebook on a desk, with side bookmark tabs, a pocket-watch timer, and grid notes.

![Atelier Field-Notes preview](screenshots/atelier-min-desktop.png)

---

## More Previews

<details>
<summary>Show Light Mode &amp; Full Mode screenshots</summary>

<br />

**Swiss Monochrome — Simple Mode (Light)**  
Warm paper version of the Simple view.

![Swiss Monochrome Simple Mode Light](screenshots/mono-min-light-desktop.png)

**Swiss Monochrome — Full Mode: Today (Dark)**  
Sidebar with live counters, quick stats, custom timer bar, and daily notes.

![Swiss Monochrome Full Mode Today Dark](screenshots/mono-full-today.png)

**Swiss Monochrome — Full Mode: Today (Light)**

![Swiss Monochrome Full Mode Today Light](screenshots/mono-full-today-light.png)

**Swiss Monochrome — Full Mode: Analytics (Dark)**  
14-day bar chart, category progress bars, 28-day heatmap, and session log.

![Swiss Monochrome Full Mode Analytics Dark](screenshots/mono-full-analytics.png)

**Swiss Monochrome — Full Mode: Analytics (Light)**

![Swiss Monochrome Full Mode Analytics Light](screenshots/mono-full-analytics-light.png)

</details>

<details>
<summary>Try the sample HTML files</summary>

<br />

Download any file below and open it directly in your browser — no server or internet required:

- [Gallery Daylight (Simple)](examples/habit-board-gallery-minimize.html)
- [Swiss Monochrome (Simple)](examples/habit-board-monochrome-minimize.html)
- [Editorial Monograph (Simple)](examples/habit-board-editorial-minimize.html)
- [Swiss Kinetic Poster (Simple)](examples/habit-board-brutalist-minimize.html)
- [Atelier Field-Notes (Simple)](examples/habit-board-atelier-minimize.html)
- [Swiss Monochrome (Full)](examples/habit-board-monochrome-normal.html)

</details>

<details>
<summary>How it works &amp; what's inside</summary>

<br />

When you ask your agent to build a page, it:
1. Picks a **layout** (`minimize` or `normal`) and **style**.
2. Follows the matching style guide in `references/`.
3. Builds a single clean HTML file with system fonts (works offline).
4. Checks the file with `scripts/audit_ui.py`.
5. Takes desktop and mobile screenshots to catch and fix visual bugs.

**Files in this repo:**
- `AGENT-INSTALL.md` — install steps your AI agent reads
- `SKILL.md` — main rules for the agent
- `references/` — the 5 style guides, simple-mode rules, and color tokens
- `scripts/audit_ui.py` — automated quality check
- `examples/` — working Habit & Focus Board demos
- `screenshots/` — preview images shown above

</details>
