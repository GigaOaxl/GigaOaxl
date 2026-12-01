#!/usr/bin/env python3
"""Render the 4 RAM-Slots gimmick SVG (3 healthy, 1 stubbornly failing)."""
from __future__ import annotations

from pathlib import Path

FONT_UI = "Inter,'Segoe UI',system-ui,-apple-system,sans-serif"
FONT_MONO = "ui-monospace,'SF Mono',Menlo,Consolas,'DejaVu Sans Mono',monospace"

THEMES = {
    "dark": dict(
        card="#0f172a",
        border="#1e293b",
        slot_bg="#141e33",
        slot_border="#24344d",
        ok="#34d399",
        accent="#38bdf8",
        err="#fbbf24",
        err_soft="rgba(251,191,36,0.14)",
        err_border="rgba(251,191,36,0.45)",
        text="#e2e8f0",
        sub="#94a3b8",
        muted="#64748b",
        pin="#334155",
    ),
    "light": dict(
        card="#ffffff",
        border="#dbe3ef",
        slot_bg="#f8fafc",
        slot_border="#cbd5e1",
        ok="#059669",
        accent="#0284c7",
        err="#d97706",
        err_soft="rgba(217,119,6,0.10)",
        err_border="rgba(217,119,6,0.45)",
        text="#0f172a",
        sub="#475569",
        muted="#64748b",
        pin="#94a3b8",
    ),
}


def render_svg(mode: str) -> str:
    t = THEMES[mode]
    slots = []
    for idx in range(4):
        x = 20 + idx * 98
        is_broken = idx == 3
        stroke = t["err_border"] if is_broken else t["slot_border"]
        fill = t["err_soft"] if is_broken else t["slot_bg"]
        led_color = t["err"] if is_broken else t["ok"]
        led_class = "flicker" if is_broken else "steady"
        status_label = "NOPE" if is_broken else "OK"
        status_color = t["err"] if is_broken else t["ok"]
        chip_color = t["err"] if is_broken else t["accent"]
        chip_opacity = "0.28" if is_broken else "0.22"
        slots.append(
            f'<g transform="translate({x}, 50)">'
            f'<rect x="0" y="0" width="86" height="52" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
            f'<rect x="10" y="9" width="14" height="12" rx="2" fill="{chip_color}" fill-opacity="{chip_opacity}"/>'
            f'<rect x="28" y="9" width="14" height="12" rx="2" fill="{chip_color}" fill-opacity="{chip_opacity}"/>'
            f'<rect x="46" y="9" width="14" height="12" rx="2" fill="{chip_color}" fill-opacity="{chip_opacity}"/>'
            f'<circle cx="74" cy="15" r="3.2" fill="{led_color}" class="{led_class}" style="animation-delay:{idx * 0.45:.2f}s"/>'
            f'<text x="10" y="38" font-family="{FONT_MONO}" font-size="9.5" fill="{t["muted"]}">DIMM {idx}</text>'
            f'<text x="76" y="38" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{status_color}">{status_label}</text>'
            f'<line x1="12" y1="47" x2="36" y2="47" stroke="{t["pin"]}" stroke-width="2" stroke-dasharray="3 3"/>'
            f'<line x1="46" y1="47" x2="74" y2="47" stroke="{t["pin"]}" stroke-width="2" stroke-dasharray="3 3"/>'
            f"</g>"
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 430 120" width="430" height="120" role="img" aria-label="4 RAM-Slots: 3 funktionieren, Slot 3 streikt">
<style>
  .steady {{ animation: okp 3.2s ease-in-out infinite; }}
  .flicker {{ animation: flk 2.4s steps(1, end) infinite; }}
  @keyframes okp {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.45; }} }}
  @keyframes flk {{ 0%, 58%, 64%, 72%, 100% {{ opacity: 1; }} 60%, 68% {{ opacity: 0.12; }} }}
  @media (prefers-reduced-motion: reduce) {{ .steady, .flicker {{ animation: none !important; }} }}
</style>
<rect x="1" y="1" width="428" height="118" rx="12" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
<text x="20" y="25" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1" fill="{t['accent']}">RAM-STATUS</text>
<text x="410" y="25" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="{t['muted']}">3 / 4 aktiv</text>
<text x="20" y="42" font-family="{FONT_UI}" font-size="12" fill="{t['sub']}">Slot 3 streikt weiter. Wir reden nicht darüber.</text>
{''.join(slots)}
</svg>
'''


def main() -> None:
    assets_dir = Path(__file__).resolve().parent.parent / "assets"
    for mode in ("dark", "light"):
        (assets_dir / f"ram-slots-{mode}.svg").write_text(render_svg(mode), encoding="utf-8")


if __name__ == "__main__":
    main()
