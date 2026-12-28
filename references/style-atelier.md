# Style Preset: Atelier Field-Notes (`atelier`)

*Inspired by Awwwards Craft / Warm Organic / Analog Stationery sites — tactile paper layers, stitched dividers, physical notebook tabs, and calm botanical inks.*

## Best For
Study notebooks, journals, habit trackers, reading/writing apps, personal planners, and warm human-centered tools meant to feel calming for hours.

## Core Rules
- **Palette:**
  - Desk mat background: `#ece5d8` with subtle radial dot-grid (`radial-gradient(rgba(44,37,32,0.035) 1px, transparent 0)`, `18px 18px`)
  - Notebook page: `#faf7f0` | Secondary card stock: `#f3ede1`
  - Ink: `#2c2520` (espresso) | Secondary: `#5c5147` | Muted: `#8c7e70`
  - Rules: `#ddd3c2` / `#c4b59e` (use **dashed** dividers for stitched paper feel)
  - Primary accents: `#b85d3b` (terracotta clay) and `#4c6b58` (botanical sage)
  - Muted category dots: `#b85d3b`, `#436d85`, `#74557a`, `#4c6b58`, `#b88424`
- **Typography (zero-CDN offline safe):**
  - Headings & diary notes: `"Bitstream Charter", "Free Schoolbook", "Georgia", serif`
  - UI & tasks: `"Cantarell", "Noto Sans", ui-sans-serif, system-ui, sans-serif`
  - Stamped labels & times: `"DejaVu Sans Mono", "Liberation Mono", ui-monospace, monospace` with `tabular-nums`.
- **Layout Architecture:**
  - **Bound notebook silhouette:** Main sheet (`border-radius: 10px 3px 3px 10px`) with layered page-edge shadows (`-6px 0 0 #d8cebd, -10px 0 0 #c9bda8, 0 18px 42px rgba(44,37,32,0.12)`) and a subtle dashed terracotta spine stitch rule inside the left edge.
  - **Physical Manila bookmark tabs** protruding off the right edge (`position: sticky; top: 24px;`) — active tab slides seamlessly into the page surface.
  - **Angled rubber-stamp countdown badge** (`transform: rotate(-1.2deg); border: 1.5px solid var(--accent);`).
  - **Circular botanical-sage checkboxes** (`border-radius: 50%`).
  - **Pocket-watch SVG timer dial:** Generate 60 radial tick marks (major every 5th tick) framing the countdown arc.
  - **Graph-paper notes textarea:** Crisp 20px subtle warm CSS linear-gradient grid behind handwritten/serif reflection notes.

## Known Gotchas (Learned from Real Review)
- **Day strip clipping:** On desktop (`>900px`), use `display: grid; grid-template-columns: repeat(11, minmax(0, 1fr));` (matching your day count) so every day sits neatly without horizontal scrollbars.
- **Mobile Manila tabs:** At `<=900px`, move tabs to the top (`order: -1`) as a clean equal-width grid (`grid-template-columns: repeat(6, minmax(0, 1fr));`) with compact padding so zero scrollbar appears on `390px` screens.
- **Form checkboxes:** Set `accent-color: var(--sage);` so alert/setting checkboxes harmonize with the botanical palette instead of OS blue.
- **Static audit note:** Subtle CSS `radial-gradient` (dot desk mat) and `linear-gradient` (graph-paper notes) are intentional tactile textures in this preset — pass `--style atelier` to `audit_ui.py`.
