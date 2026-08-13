"""
Tier2 asset extraction — ONLY pure visual assets (no baked-in text).

Outputs:
  public/assets/earth-bg.png
  public/assets/catheter-icon.png
  public/assets/sparkle-icon.png
  layout_info.json
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent
DESIGN = ROOT / "design.png"
if not DESIGN.exists():
    DESIGN = ROOT / "静态图.png"

OUT = ROOT / "public" / "assets"
OUT.mkdir(parents=True, exist_ok=True)


def to_transparent(img: Image.Image, thr: int = 18) -> Image.Image:
    rgba = img.convert("RGBA")
    arr = np.array(rgba)
    lum = arr[:, :, :3].astype(np.int16).sum(axis=2)
    alpha = arr[:, :, 3].copy()
    alpha[lum < thr * 3] = 0
    arr[:, :, 3] = alpha
    return Image.fromarray(arr, "RGBA")


def remove_text_keep_stars(hero: Image.Image) -> Image.Image:
    """Black upper plate + tiny stars only; Earth hemisphere from lower crop."""
    from collections import deque

    arr = np.array(hero.convert("RGBA"))
    h, w = arr.shape[:2]
    out = np.zeros_like(arr)
    out[:, :, 3] = 255

    lum = arr[:, :, :3].astype(np.int16).sum(axis=2)
    y_star_end = int(h * 0.58)
    star = lum[:y_star_end] > 520
    visited = np.zeros_like(star, dtype=bool)
    keep = np.zeros_like(star, dtype=bool)
    for y, x in zip(*np.where(star)):
        if visited[y, x]:
            continue
        q = deque([(y, x)])
        visited[y, x] = True
        cells: list[tuple[int, int]] = []
        while q:
            cy, cx = q.popleft()
            cells.append((cy, cx))
            for ny, nx in (
                (cy - 1, cx),
                (cy + 1, cx),
                (cy, cx - 1),
                (cy, cx + 1),
                (cy - 1, cx - 1),
                (cy - 1, cx + 1),
                (cy + 1, cx - 1),
                (cy + 1, cx + 1),
            ):
                if (
                    0 <= ny < y_star_end
                    and 0 <= nx < w
                    and star[ny, nx]
                    and not visited[ny, nx]
                ):
                    visited[ny, nx] = True
                    q.append((ny, nx))
        if len(cells) <= 8:
            for cy, cx in cells:
                keep[cy, cx] = True
    out[:y_star_end][keep] = arr[:y_star_end][keep]

    # Earth / glow only — below all title & debut bands
    y_earth = int(h * 0.52)
    out[y_earth:] = arr[y_earth:]
    blend = 50
    for i in range(blend):
        a = i / blend
        y = y_earth - blend + i
        if y < 0:
            continue
        out[y] = (
            out[y].astype(np.float32) * (1 - a) + arr[y].astype(np.float32) * a
        ).astype(np.uint8)

    return Image.fromarray(out, "RGBA").convert("RGB")


def crop_catheter(img: Image.Image) -> Image.Image:
    w, h = img.size
    y0, y1 = int(h * 0.825), int(h * 0.86)
    x0, x1 = int(w * 0.34), int(w * 0.66)
    crop = to_transparent(img.crop((x0, y0, x1, y1)), thr=14)
    bb = crop.getbbox()
    if bb:
        crop = crop.crop(bb)
    return crop


def crop_sparkle(img: Image.Image) -> Image.Image:
    w, h = img.size
    crop = to_transparent(img.crop((int(w * 0.88), int(h * 0.94), w - 10, h - 10)), thr=28)
    bb = crop.getbbox()
    if bb:
        crop = crop.crop(bb)
    return crop


def main() -> None:
    if not DESIGN.exists():
        raise SystemExit("Missing design.png / 静态图.png")

    img = Image.open(DESIGN).convert("RGBA")
    w, h = img.size
    print(f"source: {DESIGN.name} {w}x{h}")

    hero = img.crop((0, 0, w, int(h * 0.545)))
    earth_bg = remove_text_keep_stars(hero)
    earth_path = OUT / "earth-bg.png"
    earth_bg.save(earth_path, optimize=True)
    print("wrote", earth_path, earth_bg.size)

    cath = crop_catheter(img)
    cath_path = OUT / "catheter-icon.png"
    cath.save(cath_path)
    print("wrote", cath_path, cath.size)

    spark = crop_sparkle(img)
    spark_path = OUT / "sparkle-icon.png"
    spark.save(spark_path)
    print("wrote", spark_path, spark.size)

    for name in (
        "hero-exact.png",
        "about-exact.png",
        "hero-full.png",
        "about-band.png",
        "earth-static.png",
        "earth-hero-clean.png",
        "design-full.png",
        "catheter.png",
        "sparkles.png",
    ):
        p = OUT / name
        if p.exists():
            p.unlink()
            print("removed", p.name)

    layout = {
        "design": {"width": w, "height": h, "file": DESIGN.name},
        "background": "#000000",
        "assets": {
            "earth_bg": "/assets/earth-bg.png",
            "catheter_icon": "/assets/catheter-icon.png",
            "sparkle_icon": "/assets/sparkle-icon.png",
        },
        "typography": {
            "nav_left": "SensCardio Medical",
            "nav_right": "lluminating the Heart in 4D",
            "hero_title_line1": "Next-Gen 4D-ICE Catheters: Redefining",
            "hero_title_line2": "Electrophysiology and Structural Heart Care",
            "hero_debut": "Global Debut · Early 2027",
            "about_title": "ABOUT US",
            "about_body": "Founded in 2024, SensCardio Medical is a privately held, venture-backed medical device company based in Boston.",
            "contact_before": "Our team is expanding rapidly. If you would like to be a part of our innovative team, please contact us at ",
            "contact_email": "info@senscardio.com",
        },
    }
    (ROOT / "layout_info.json").write_text(
        json.dumps(layout, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("wrote layout_info.json")


if __name__ == "__main__":
    main()
