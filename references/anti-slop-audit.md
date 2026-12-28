# Anti-Slop UI Audit Checklist

Use this checklist when reviewing or refactoring an existing web UI so it sheds default AI-template aesthetics.

| Slop Pattern | Precision Replacement |
|---|---|
| Muddy navy/slate dark mode (`#0b0f17`, `#0f172a`, `#151e2e`) with neon sky/purple accents | True neutral carbon (`#0b0b0c` / `#0e0e10`) or warm paper (`#fafaf9` / `#f4f4f2`) with monochrome ink controls |
| Glowing mesh gradients or blurred purple/blue blobs | Flat matte surfaces separated by `1px` hairline borders |
| Nested rounded cards (`border-radius: 14px`) inside rounded containers | Open canvas + `1px` horizontal/vertical hairline dividers (`.stat-strip`, `.row`, `.sec-head`) |
| Thick colored left borders (`border-left: 4px solid ...`) on cards | Subtle `6–7px` semantic dot next to the title or monospace code |
| Translucent rainbow pill badges (`background: color + 22`) everywhere | Plain muted monospace metadata separated by `·` (e.g., `20% · 0/9 · 22 files`) |
| Filled button chips for links inside checklist rows | Quiet inline underlined monospace filenames aligned to the right edge |
| Floating bottom timer/toolbar pill overlapping content | Docked utility strip in the left sidebar footer (never obscures scrolling content) |
| Generic marketing hero copy (*"Cockpit"*, *"Supercharge"*, *"All-in-one Pro"*) | Direct functional titles (*"Study plan"*, *"Schedule"*, *"Hours"*, *"Settings"*) |
| Mouse-only click chrome & puffy tab pills | Underline tabs (`.u-tab` / `.day-tab`) + keyboard shortcuts (`1–6`, `J`/`K`, `Space`, `R`) |
| Inconsistent alignment & proportional digits in clocks/tables | `font-family: var(--mono); font-variant-numeric: tabular-nums;` on every number/time |
| Unbounded 3-card feature grids with generic icons | Show real interactive lists, tables, agendas, or command controls |
| Redundant status pills (*"Fully Offline"*, *"Auto-saved"*, *"Live"*) in headers | Put one quiet metadata line in the subtitle or next to the input it actually describes |

## Quick Self-Test Before Shipping
1. Remove every border-radius > `8px` from layout containers — does the hierarchy still read cleanly from spacing, typography, and `1px` hairlines?
2. Squint at the page — do more than 1–2 elements scream with bright color? If yes, dial them back to `--ink` / `--ink-2` / `--ink-3`.
3. Open on `1440×900` **and** `390×844` — is anything clipped, overlapped, or showing mobile-only chrome on desktop?
4. Jump directly to secondary tabs (`#schedule`, `#timer`, `#settings`) — is the sidebar state complete on initial load?
