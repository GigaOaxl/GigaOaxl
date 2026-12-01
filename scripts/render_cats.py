#!/usr/bin/env python3
"""Update feed counter and render the interactive 'feed the two cats' SVG cards."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

FONT_UI = "Inter,'Segoe UI',system-ui,-apple-system,sans-serif"
FONT_MONO = "ui-monospace,'SF Mono',Menlo,Consolas,'DejaVu Sans Mono',monospace"
USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$")

THEMES = {
    "dark": dict(
        card="#0f172a",
        border="#1e293b",
        accent="#38bdf8",
        accent_soft="rgba(56,189,248,0.12)",
        accent_border="rgba(56,189,248,0.38)",
        amber="#fbbf24",
        cat_stroke="#e2e8f0",
        cat_fill="#162033",
        text="#e2e8f0",
        sub="#94a3b8",
        muted="#64748b",
    ),
    "light": dict(
        card="#ffffff",
        border="#dbe3ef",
        accent="#0284c7",
        accent_soft="rgba(2,132,199,0.09)",
        accent_border="rgba(2,132,199,0.35)",
        amber="#d97706",
        cat_stroke="#0f172a",
        cat_fill="#f1f5f9",
        text="#0f172a",
        sub="#475569",
        muted="#64748b",
    ),
}


def sanitize_username(raw: str) -> str:
    cleaned = raw.strip().lstrip("@")
    return cleaned if USERNAME_PATTERN.match(cleaned) else "jemand"


def render_svg(mode: str, count: int, last_feeder: str) -> str:
    t = THEMES[mode]
    counter_label = f"{count}x gefüttert"
    if last_feeder:
        status_line = f"Zuletzt von @{last_feeder[:20]}"
    else:
        status_line = "Warten noch auf das erste Leckerli."

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 430 120" width="430" height="120" role="img" aria-label="Zwei Katzen füttern: {escape(counter_label)}">
<style>
  .blink {{ transform-box: fill-box; transform-origin: center; animation: blk 5.5s infinite; }}
  .blink2 {{ transform-box: fill-box; transform-origin: center; animation: blk 6.8s 1.7s infinite; }}
  @keyframes blk {{ 0%, 92%, 100% {{ transform: scaleY(1); }} 95% {{ transform: scaleY(0.1); }} }}
  @media (prefers-reduced-motion: reduce) {{ .blink, .blink2 {{ animation: none !important; }} }}
</style>
<rect x="1" y="1" width="428" height="118" rx="12" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>

<text x="20" y="25" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1" fill="{t['accent']}">ZWEI KATZEN</text>
<text x="410" y="25" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="{t['muted']}">{escape(counter_label)}</text>

<text x="20" y="54" font-family="{FONT_UI}" font-size="14" font-weight="600" fill="{t['text']}">Kurz Leckerli dalassen?</text>
<text x="20" y="74" font-family="{FONT_UI}" font-size="12" fill="{t['sub']}">{escape(status_line)}</text>

<rect x="20" y="84" width="142" height="23" rx="6" fill="{t['accent_soft']}" stroke="{t['accent_border']}" stroke-width="1"/>
<text x="91" y="99" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{t['accent']}">Leckerli geben -&gt;</text>

<!-- Cat 1 (left, calm) -->
<g transform="translate(278, 44)" fill="none" stroke="{t['cat_stroke']}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <path d="M8 22 L10 6 L22 15 Q32 12 42 15 L54 6 L56 22 Q60 36 52 48 Q32 56 12 48 Q4 36 8 22 Z" fill="{t['cat_fill']}"/>
  <circle cx="22" cy="30" r="2.2" fill="{t['accent']}" stroke="none" class="blink"/>
  <circle cx="42" cy="30" r="2.2" fill="{t['accent']}" stroke="none" class="blink"/>
  <path d="M29 36 L32 39 L35 36"/>
  <path d="M12 35 L4 34 M12 39 L5 41 M52 35 L60 34 M52 39 L59 41" stroke-width="1.2" stroke="{t['muted']}"/>
</g>

<!-- Cat 2 (right, slightly smaller) -->
<g transform="translate(348, 52)" fill="none" stroke="{t['cat_stroke']}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <path d="M6 19 L8 5 L19 13 Q28 10 37 13 L48 5 L50 19 Q53 31 46 42 Q28 49 10 42 Q3 31 6 19 Z" fill="{t['cat_fill']}"/>
  <circle cx="19" cy="26" r="2" fill="{t['amber']}" stroke="none" class="blink2"/>
  <circle cx="37" cy="26" r="2" fill="{t['amber']}" stroke="none" class="blink2"/>
  <path d="M25 31 L28 34 L31 31"/>
  <path d="M10 31 L3 30 M10 35 L4 36 M46 31 L53 30 M46 35 L52 36" stroke-width="1.2" stroke="{t['muted']}"/>
</g>
</svg>
'''


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    data_path = repo_root / "data" / "cats.json"
    data_path.parent.mkdir(parents=True, exist_ok=True)

    if data_path.exists():
        state = json.loads(data_path.read_text(encoding="utf-8"))
    else:
        state = {"count": 0, "last_feeder": ""}

    if len(sys.argv) == 3 and sys.argv[1] == "--feeder":
        state["count"] = int(state.get("count", 0)) + 1
        state["last_feeder"] = sanitize_username(sys.argv[2])
        data_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")

    count = int(state.get("count", 0))
    last_feeder = str(state.get("last_feeder", ""))

    # Versioned filename (cats-dark-<count>.svg) bypasses Fastly/GitHub CDN path caching completely.
    assets_dir = repo_root / "assets"
    for old_svg in assets_dir.glob("cats-*.svg"):
        old_svg.unlink()
    for mode in ("dark", "light"):
        (assets_dir / f"cats-{mode}-{count}.svg").write_text(render_svg(mode, count, last_feeder), encoding="utf-8")

    readme_path = repo_root / "README.md"
    if readme_path.exists():
        readme_text = readme_path.read_text(encoding="utf-8")
        updated = re.sub(
            r"(?:https://raw\.githubusercontent\.com/GigaOaxl/GigaOaxl/main/)?assets/cats-(dark|light)(?:-\d+)?\.svg(?:\?v=\d+)?",
            rf"assets/cats-\1-{count}.svg",
            readme_text,
        )
        if updated != readme_text:
            readme_path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
