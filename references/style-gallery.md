# Style Preset: Gallery Daylight (`gallery`)

*Inspired by Awwwards Clean/Minimal SOTD websites, Apple / Airbnb / Notion calm daylight product craft, and modern editorial gallery layouts.*

## Best For
Everyday user-facing apps, study planners, personal dashboards, booking/schedule tools, calm productivity products, and widescreen web apps that should feel airy, immediately inviting, and confident without looking like a dense developer tool.

## Core Rules
- **Palette:**
  - Gallery canvas: `#f8f8f6` (warm stone-white — never stark clinical `#ffffff` or flat cool grey)
  - Elevated surface: `#ffffff` | Soft tint: `#f0f0ec`
  - Ink: `#111111` (crisp near-black) | Secondary: `#52524e` | Muted: `#85857e`
  - Borders: `#e4e4de` (gentle hairline) | Strong: `#cfcfc6`
  - Primary CTA: stark ink `#111111` with `#ffffff` text
  - Utility links / PDF pills: calm cobalt `#1d4ed8` on `#eff4ff`
  - Completion / positive state: botanical green `#15803d` on `#eefbf3`
  - Notice / warning: warm parchment `#fff8e6`, border `#f3d796`, ink `#8a5200`
- **Typography (zero-CDN offline safe):**
  - Display dates & section headlines: `"Bitstream Charter", "Georgia", serif` (tight `-0.025em` to `-0.03em` tracking, strong scale contrast `clamp(32px, 3.3vw, 48px)`).
  - UI & readable body: `"Cantarell", "Noto Sans", ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif` at comfortable **16px** base.
  - Numbers/clocks: `font-variant-numeric: tabular-nums;` (avoid forcing developer monospace everywhere — keep it friendly!).
- **Geometry & Depth:**
  - Comfortable soft radii: `16px` major panels, `10px` buttons/inputs, `999px` pill tabs/file links.
  - Separation via subtle contrast (`#ffffff` sitting on `#f8f8f6`) and clean `1px solid #e4e4de` borders — avoid heavy dark shadows.
- **Full-Width Spatial Layout (no narrow mobile-tube!):**
  - Sticky full-bleed topbar (`backdrop-filter: blur(12px)`, `rgba(248,248,246,0.9)`, `border-bottom: 1px solid var(--line)`).
  - Wide fluid container: `max-width: 1520px; padding: ... clamp(20px, 3.5vw, 52px);` so widescreen laptops never show giant empty dead margins.
  - Asymmetric 2-pane main workspace: sticky left hero/utility rail (`minmax(310px, 390px)`) + open right canvas (`minmax(0, 1fr)`).
  - Content cards split horizontally (`minmax(190px, 240px)` title/meta left + `1fr` spacious interactive rows right).
  - Multi-column board grids (`repeat(auto-fill, minmax(290px, 1fr))`) for multi-day overviews and 2-column grids for file shelves.

## Known Gotchas (Learned from Real Review)
- **Avoid narrow `max-width: 700px` centered columns** on desktop — it wastes half of a 1440–1920px laptop screen and feels like a stretched mobile view.
- **Shared `localStorage` dirty strings:** Sanitize venue/label text when sharing state across styles so nested parentheses like `(RB GF3 (Closed-book Essay, 1 hr))` never occur.
- **Stop link clicks inside `<label>` rows:** Call `e.stopPropagation()` on pill/file `<a>` links nested inside clickable checkbox `<label>` rows so opening a PDF doesn't accidentally check off the task.
- **Form checkboxes:** Set `accent-color: var(--done);` (or `var(--ink)`) so checkboxes stay harmonious.
