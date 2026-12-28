# Agent Install Instructions — `anti-slop-ui`

Follow these steps to install the **anti-slop-ui** skill from `https://github.com/RashithRandlE/anti-slop-ui` and verify it works in this environment.

## 1. Pick the skills directory
- **Antigravity / Gemini CLI:** `~/.gemini/config/skills/anti-slop-ui/`
- **Claude Code:** `~/.claude/skills/anti-slop-ui/`
- If this environment uses a different skills path (or you are unsure), ask the user before copying.
- If an older `~/.gemini/config/skills/swiss-monochrome-ui/` (or matching) folder already exists, ask the user whether to keep it alongside `anti-slop-ui`, overwrite it, or remove it.

## 2. Shallow-clone into a temporary folder
```bash
git clone --depth 1 https://github.com/RashithRandlE/anti-slop-ui.git /tmp/anti-slop-ui-install
```

## 3. Copy only the skill files
Skip `examples/` and `screenshots/` to keep the installed skill compact:
```bash
mkdir -p "<TARGET_SKILL_DIR>"
cp /tmp/anti-slop-ui-install/SKILL.md "<TARGET_SKILL_DIR>/"
cp -r /tmp/anti-slop-ui-install/references "<TARGET_SKILL_DIR>/"
cp -r /tmp/anti-slop-ui-install/scripts "<TARGET_SKILL_DIR>/"
chmod +x "<TARGET_SKILL_DIR>/scripts/audit_ui.py"
```

## 4. Align paths & skill name
Inside `<TARGET_SKILL_DIR>/SKILL.md`:
- Update any hardcoded path referencing `~/.gemini/config/skills/swiss-monochrome-ui/scripts/audit_ui.py` to `<TARGET_SKILL_DIR>/scripts/audit_ui.py`.
- Align the YAML frontmatter `name` (and slash-command note, if desired) with the installed folder name (`anti-slop-ui`).

## 5. Verify & clean up
```bash
python3 -m py_compile "<TARGET_SKILL_DIR>/scripts/audit_ui.py"
python3 "<TARGET_SKILL_DIR>/scripts/audit_ui.py" --help
rm -rf /tmp/anti-slop-ui-install
```

## 6. Report back to the user
Reply concisely with:
- The exact installed path and how to invoke the skill.
- Quick reminder of the options:
  - **Modes:** `minimize` (HCI-first, max 3 plain tabs, `<details>` disclosure, widescreen) and `normal` (full workspace, sidebar, charts, shortcuts).
  - **Styles:** `gallery`, `monochrome`, `editorial`, `brutalist`, and `atelier`.
