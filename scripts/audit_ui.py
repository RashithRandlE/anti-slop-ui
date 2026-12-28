#!/usr/bin/env python3
"""Static audit script for single-file HTML apps across the 5 curated styles and 2 modes."""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile

SLOP_COLORS = {
    "#0b0f17": "Tailwind navy-black dark background",
    "#0f172a": "Default Tailwind slate-900",
    "#151e2e": "Slate-blue card background",
    "#1e293b": "Default Tailwind slate-800",
    "#38bdf8": "Default neon sky-blue accent",
    "#6366f1": "Default indigo AI-slop accent",
    "#8b5cf6": "Default violet AI-slop accent",
}


def audit(path: str, style: str, mode: str) -> int:
    if not os.path.exists(path):
        print(f"ERROR: file not found: {path}")
        return 2

    html = open(path, encoding="utf-8").read()
    warnings = []
    errors = []

    # 1. JS syntax check via node --check
    scripts = re.findall(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", html, re.S | re.I)
    node = shutil.which("node")
    if node and scripts:
        for i, body in enumerate(scripts, 1):
            with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as tf:
                tf.write(body)
                tmp = tf.name
            try:
                res = subprocess.run([node, "--check", tmp], capture_output=True, text=True)
                if res.returncode != 0:
                    errors.append(f"JS syntax error in <script> #{i}: {res.stderr.strip()}")
            finally:
                os.unlink(tmp)
    elif scripts and not node:
        warnings.append("node not found — skipped JS syntax check")

    # 2. Slop palette check
    low = html.lower()
    for hx, desc in SLOP_COLORS.items():
        if hx in low:
            warnings.append(f"Slop color detected: {hx} ({desc})")

    # 3. Gradient / glow check (atelier intentionally uses subtle paper/graph-paper gradients)
    if style != "atelier" and re.search(r"linear-gradient\(|radial-gradient\(", low):
        warnings.append("CSS gradient detected — prefer flat matte surfaces (or pass --style atelier for paper/graph textures)")

    # 4. External CDN / remote font check
    cdns = re.findall(r'(?:href|src)="(https?://(?:fonts\.googleapis|cdn\.|unpkg\.com|cdnjs\.)[^"]+)"', html, re.I)
    if cdns:
        warnings.append(f"External CDN/font dependency ({len(cdns)}): {cdns[0]}")

    # 5. CSS specificity trap: .mobile-menu-btn declared before .btn
    pos_mob = html.find(".mobile-menu-btn")
    pos_btn = html.find("\n  .btn {")
    if pos_mob != -1 and pos_btn != -1 and pos_mob < pos_btn and ".btn.mobile-menu-btn" not in html:
        warnings.append(".mobile-menu-btn may be overridden by later .btn { display: inline-flex } — use .btn.mobile-menu-btn")

    # 6. Narrow number input without hidden spinner
    if re.search(r'type="number"', html) and "webkit-inner-spin-button" not in html:
        warnings.append("type='number' present without hiding native spin buttons (can clip 3-digit values)")

    # 7. Native checkbox accent-color check
    if re.search(r'type="checkbox"', html) and "accent-color" not in html:
        warnings.append("Native checkboxes present without accent-color (may render bright default OS blue)")

    # 8. Wrapping nav ::after underline collision hint
    if style == "editorial" and re.search(r"bottom:\s*-10px", html):
        warnings.append("Negative bottom offset underline detected — may cut across row 2 when nav wraps on mobile")

    # 9. Tabular numbers check
    if "tabular-nums" not in html:
        warnings.append("Missing font-variant-numeric: tabular-nums for clocks/tables/metrics")

    # 10. Narrow mobile-tube check for gallery / minimize mode
    if style == "gallery" or mode == "minimize":
        maxw = [int(x) for x in re.findall(r"max-width:\s*(\d+)px", html)]
        # Exclude @media queries by checking only container max-widths >= 550
        page_maxw = [x for x in maxw if x >= 600]
        if page_maxw and max(page_maxw) < 1000:
            warnings.append(f"Main container max-width looks narrow ({max(page_maxw)}px) — use 1200–1520px asymmetric layout on widescreen")

    # 11. Large card border-radius check (brutalist enforces 0px; gallery allows up to 16px)
    big_radii = re.findall(r"border-radius:\s*(\d+)px", html)
    if style == "brutalist" and any(int(r) > 0 for r in big_radii):
        bad = sorted({int(r) for r in big_radii if int(r) > 0})
        warnings.append(f"Non-zero border-radius found in brutalist style: {bad}px (prefer 0px)")
    elif style not in ("brutalist", "gallery"):
        too_round = sorted({int(r) for r in big_radii if 14 <= int(r) <= 40})
        if too_round:
            warnings.append(f"Large card-style border-radius found: {too_round}px (prefer 4–10px)")

    # 12. Verify relative local file references
    base_dir = os.path.dirname(os.path.abspath(path))
    rels = set(re.findall(r'(?:rel|path|p):\s*"([^"]+\.(?:pdf|png|jpg|md|docx|xlsx))"', html, re.I))
    for grp in re.findall(r"links:\s*\[([^\]]*)\]", html):
        rels.update(re.findall(r'"([^"]+\.(?:pdf|png|jpg|md|docx|xlsx))"', grp, re.I))
    missing = [r for r in sorted(rels) if not os.path.exists(os.path.join(base_dir, r))]
    if missing:
        errors.append(f"{len(missing)} broken local file reference(s): {missing[:5]}")

    print(f"=== UI Audit [{style} | {mode}]: {os.path.basename(path)} ===")
    print(f"Inline scripts: {len(scripts)} | Local refs: {len(rels)}")
    if errors:
        print(f"ERRORS ({len(errors)}):")
        for e in errors:
            print(f"  [ERR]  {e}")
    if warnings:
        print(f"WARNINGS ({len(warnings)}):")
        for w in warnings:
            print(f"  [WARN] {w}")
    if not errors and not warnings:
        print("CLEAN: 0 errors, 0 warnings.")
    return 1 if errors else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Audit single-file HTML against curated styles & modes.")
    ap.add_argument("path", help="Path to HTML file")
    ap.add_argument("--style", choices=["gallery", "monochrome", "editorial", "brutalist", "atelier"], default="monochrome")
    ap.add_argument("--mode", choices=["normal", "minimize"], default="normal")
    args = ap.parse_args()
    sys.exit(audit(args.path, args.style, args.mode))
