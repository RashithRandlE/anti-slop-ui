# Complexity Mode: Minimize Mode (`minimize`)

A **mode** (orthogonal to the 5 visual styles!) that prioritizes **effortless usability for everyday, non-technical users** over dense power-user telemetry. You can combine **`minimize`** mode with **any** of the 5 styles (`gallery`, `monochrome`, `editorial`, `brutalist`, `atelier`).

## When to Use `normal` vs. `minimize`
- **`normal` mode (Full):** Power users, multi-metric workspaces, analytics charts, granular per-block time editing, keyboard shortcut chrome, full settings tables, JSON backup controls visible in nav.
- **`minimize` mode (HCI-First / Simple):** Everyday users, students, calm focus tools, mobile-friendly planners, or anytime a user says *"too bloated"*, *"too many details"*, *"keep it simple"*, *"easy for normal people"*.

## Core HCI / Human-Factors Rules

1. **Hick's Law — Maximum 3 primary views.**
   Example: `Today` · `All Days` · `Files` (instead of 6–8 tabs). Put **one** unmistakable primary CTA per screen (e.g., `Start timer`).
2. **Progressive Disclosure (Jakob Nielsen) — Hide secondary controls until asked.**
   Tuck non-daily options (start time preferences, exam date edits, folder path, JSON backup/restore, reset, daily notes scratchpad) inside clean collapsible `<details>` disclosures (`Show` / `Hide`).
3. **Fitts's Law — Generous, forgiving targets.**
   - Minimum `44px–46px` button height.
   - `20px–22px` round/large checkboxes.
   - Full-row clickable task `<label>` items (remember `e.stopPropagation()` on inline `<a>` file links!).
4. **Recognition Over Recall — Plain human language.**
   - Use full readable titles (`Probability & Statistics`, *not* `SMA2306`).
   - Clean document labels (`Lecture 2 — Conditional & Bayes`, *not* `Lecture 02 (2) (5).pdf`).
   - Eliminate jargon (`Cascade`, `Pomo 50/10`, `Telemetry`, `Cockpit`, `[01]`, `KEYS 1-6 · J/K`).
5. **Calm Cognitive Load — Zero anxiety chrome.**
   - Show `"13 days left"` instead of frantic ticking `13d 12h 23m 14s`.
   - Remove redundant pills, priority codes, and stacked micro-badges.
   - Omit heavy SVG analytics dashboards & session history tables unless explicitly requested.
6. **Full-Display Confidence — Never build a narrow mobile tube.**
   Simple does **not** mean cramped `max-width: 700px` centered in empty space! On desktop (`>=1080px`), use a balanced wide container (`max-width: 1440px–1520px`) with an **asymmetric 2-pane split** (sticky context/timer rail on left + spacious task canvas on right) and **multi-column grids** on overview/files views so users see everything at a glance with minimal scrolling.
7. **Forgiveness & Feedback (Nielsen #1 / #5).**
   - Auto-save quietly without forcing manual save clicks.
   - Show one calm progress readout (`3 of 10 done today`) with a smooth fill bar.
   - Confirm destructive actions (like clearing checkmarks) clearly.
