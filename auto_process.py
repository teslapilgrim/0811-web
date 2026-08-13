"""
Tier2 asset helper.

Prefer hand-authored layered assets:
  public/assets/starry-night.png
  public/assets/earth-halo.png
  public/assets/glowing-earth.png
  public/assets/sparkle-icon.png

Do NOT regenerate earth-bg.png (text baked into atmospheric glow).
Catheter is rendered as SVG in the app for crisp edges.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "public" / "assets"

REQUIRED = [
    "starry-night.png",
    "earth-halo.png",
    "glowing-earth.png",
    "sparkle-icon.png",
]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    missing = [n for n in REQUIRED if not (OUT / n).exists()]
    if missing:
        raise SystemExit(f"Missing required assets: {', '.join(missing)}")

    # Remove known-broken auto slices if still present
    for bad in ("earth-bg.png", "hero-exact.png", "about-exact.png"):
        p = OUT / bad
        if p.exists():
            p.unlink()
            print("removed", p.name)

    layout = {
        "background": "#000000",
        "assets": {
            "starry_night": "/assets/starry-night.png",
            "earth_halo": "/assets/earth-halo.png",
            "glowing_earth": "/assets/glowing-earth.png",
            "sparkle_icon": "/assets/sparkle-icon.png",
            "catheter": "inline-svg (App.tsx CatheterIcon)",
        },
        "blend": {
            "earth_halo": "mix-blend-mode: screen; opacity: 0.85",
        },
        "notes": [
            "Do not auto-crop earth-bg from design — Global Debut sits on glow",
            "Use layered starry + halo + earth instead",
            "Catheter uses crisp SVG, not auto cutout",
        ],
    }
    (ROOT / "layout_info.json").write_text(
        json.dumps(layout, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("layout_info.json updated")
    for n in REQUIRED:
        print("ok", n)


if __name__ == "__main__":
    main()
