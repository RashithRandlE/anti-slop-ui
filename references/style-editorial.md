# Style Preset: Editorial Monograph (`editorial`)

*Inspired by Awwwards Editorial Serif SOTD winners (Jordan Gilroy, Truekind, SavoirFaire©) and print literary journals (Kinfolk, Cereal).*

## Best For
Study planners, reading logs, knowledge bases, personal essays, portfolios, research dashboards, and calm long-form tools.

## Core Rules
- **Palette:**
  - Canvas: `#f6f2ea` (warm alabaster)
  - Elevated paper: `#fcfaf5`
  - Ink: `#1a1815` | Secondary: `#514b43` | Muted: `#837b70`
  - Rules: `#d9d1c3` (light hairline), `#1a1815` (strong editorial rule)
  - Single accent: `#7c2d28` (oxblood burgundy)
  - Optional muted category dots: `#7c2d28`, `#24526b`, `#5c436b`, `#2f5b46`, `#8f5c2e`
- **Typography (zero-CDN offline safe):**
  - Display & section titles: `"Bitstream Charter", "Georgia", "Liberation Serif", "DejaVu Serif", serif` (use italic for accents, dates, active nav items, and pull-quotes).
  - Body: `"Cantarell", "Noto Sans", "Liberation Sans", ui-sans-serif, system-ui, sans-serif`
  - Metadata / clocks / Roman numerals: `"Nimbus Mono PS", "Liberation Mono", "DejaVu Sans Mono", ui-monospace, monospace` with `tabular-nums`.
- **Layout Architecture:**
  - **No sidebar.** Use a centered broadsheet container (`max-width: 1120px`).
  - Thin uppercase metadata bar above a dramatic serif masthead (`<h1>The Mid-Semester <em>Ledger</em></h1>`) with a quiet right-side bordered utility/timer dock.
  - **Double-rule nav:** `border-top: 2px solid var(--ink); border-bottom: 1px solid var(--ink);` with Roman-numeral indices (`I. Overview`, `II. Schedule`…).
  - Asymmetrical editorial hero: `grid-template-columns: 1.28fr 0.72fr` with a large italic display stat/countdown on the right beside a vertical hairline divider.
  - **Dotted print leaders** on file/library index rows (`flex: 1; border-bottom: 1px dotted var(--rule);`) aligning filenames to page counts.
  - Pull-quote formula/callout boxes (`background: var(--paper); border-left: 2px solid var(--accent);`).

## Known Gotchas (Learned from Real Review)
- **Wrapping nav active underline:** Never use `::after { bottom: -10px; }` on flex-wrapping nav links — on mobile it cuts across row 2! Put `border-bottom: 2px solid var(--accent);` directly on the active `<button>`.
- **Day-tab vertical scrollbar:** Always set `overflow-y: hidden;` alongside `overflow-x: auto;` on `.day-tabs`, and avoid negative `margin-bottom: -1px` inside overflow containers.
- **Short venue/code orphans:** Use non-breaking space (`\u00a0`, e.g., `RB\u00a0GF3`) so short codes don't wrap alone onto a second line.
- **Form checkboxes:** Set `accent-color: var(--accent);` so alert/setting checkboxes render in oxblood instead of default OS blue.
