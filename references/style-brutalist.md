# Style Preset: Swiss Kinetic Poster (`brutalist`)

*Inspired by Awwwards Brutalism & Typography Honors — exposed structural grids, mid-century Swiss poster hierarchy, and raw functional contrast.*

## Best For
Event sites, sprint/deadline trackers, creative studios, developer tools, bold utilities, and high-energy dashboards that must stand out immediately.

## Core Rules
- **Geometry:** `* { border-radius: 0 !important; }` — strictly sharp corners everywhere. Zero drop shadows, zero glows, zero gradients.
- **Palette:**
  - Canvas: `#efece6` (newsprint off-white)
  - Panel surface: `#f7f5f0`
  - Structural ink & borders: `#0d0d0d` (`1.5px solid #0d0d0d` on outer frame and major cells)
  - Primary signal accent: `#e63b2e` (vermilion red — countdown/exam urgency only)
  - Active highlight state: `#e9f726` (acid yellow — active nav tab, active day, hover highlight, `X` checkmark ink)
  - Category square markers (`8×8px` with `1px` black border): `#e63b2e`, `#0055ff`, `#6b21a8`, `#007a4d`, `#c2410c`.
- **Typography (zero-CDN offline safe):**
  - Poster display: `"Nimbus Sans Narrow", "Liberation Sans", "Helvetica Neue", Arial, sans-serif` — bold uppercase, tight tracking (`-0.03em` to `-0.04em`), compressed line-height (`0.86–0.92`).
  - Body: `"Liberation Sans", "Noto Sans", Arial, sans-serif`
  - Indices / controls / tickers: `"Liberation Mono", "DejaVu Sans Mono", ui-monospace, monospace` with `tabular-nums`.
- **Layout Architecture:**
  - Top full-width void-black status ticker bar (`#0d0d0d` bg, `#efece6` ink, `#e9f726` highlight markers).
  - Exposed grid frame (`border-left` / `border-right: 1.5px solid #0d0d0d`).
  - **3-column poster masthead:** oversized uppercase title | solid vermilion countdown cell | light utility/timer cell.
  - **Full-width horizontal cell navigation:** `display: grid; grid-template-columns: repeat(6, 1fr);` with `[01]`–`[06]` labels.
  - Solid black section headers (`.sec-head`) with acid-yellow right-aligned action links.
  - Checkboxes render a bold mono **`X`** (`color: #e9f726` on `#0d0d0d` fill).
  - Timer displays as a stark **inverted black block** with a massive poster readout and sharp `14px` horizontal progress bar.
  - Bar charts use sharp `rx="0"` rectangles and solid horizontal baselines (no dashed gridlines).

## Known Gotchas (Learned from Real Review)
- **Mobile 3×2 nav double borders:** When collapsing `.br-nav` to `repeat(3, 1fr)` on `<=900px`, clear right border on `.br-nav button:nth-child(3n) { border-right: none; }` and bottom border on `:nth-child(n+4)`.
- **Ghost secondary buttons:** Give ghost timer controls (like `SKIP`) a subtle muted border (`border-color: #9b9890;`) so they read clearly beside bordered brutalist buttons.
- **Form checkboxes:** Set `accent-color: var(--ink);` on standard alert/setting checkboxes so they render void-black instead of OS blue.
