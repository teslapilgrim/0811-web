"""Tier2: analyze design.png, crop assets, emit layout_info.json."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageStat

ROOT = Path(__file__).resolve().parent
DESIGN = ROOT / "design.png"
OUT_DIR = ROOT / "public" / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def avg_color(img: Image.Image, box: tuple[int, int, int, int]) -> str:
    crop = img.crop(box).convert("RGB")
    s = ImageStat.Stat(crop)
    r, g, b = (int(v) for v in s.mean[:3])
    return f"#{r:02x}{g:02x}{b:02x}"


def save_crop(img: Image.Image, box: tuple[int, int, int, int], name: str) -> dict:
    crop = img.crop(box)
    path = OUT_DIR / name
    crop.save(path, optimize=True)
    x0, y0, x1, y1 = box
    return {
        "file": f"/assets/{name}",
        "box": {"x": x0, "y": y0, "w": x1 - x0, "h": y1 - y0},
        "path": str(path.relative_to(ROOT)).replace("\\", "/"),
    }


def make_transparent_dark(img: Image.Image, threshold: int = 28) -> Image.Image:
    rgba = img.convert("RGBA")
    pixels = list(rgba.getdata())
    out = []
    for r, g, b, a in pixels:
        if r < threshold and g < threshold and b < threshold:
            out.append((0, 0, 0, 0))
        else:
            out.append((r, g, b, a))
    rgba.putdata(out)
    return rgba


def main() -> None:
    if not DESIGN.exists():
        raise SystemExit(f"Missing {DESIGN}")

    img = Image.open(DESIGN).convert("RGBA")
    W, H = img.size
    print(f"design: {W}x{H}")

    # Layout bands estimated from the provided design (3820 x 4096)
    # Hero / earth occupies roughly the upper ~52%
    hero_box = (0, 0, W, int(H * 0.52))
    # Earth visual: lower part of hero (avoid nav text band)
    earth_box = (0, int(H * 0.12), W, int(H * 0.54))
    # About / contact band
    about_box = (0, int(H * 0.54), W, H)

    # Catheter: centered horizontal device in mid-lower third
    cath_box = (
        int(W * 0.38),
        int(H * 0.72),
        int(W * 0.62),
        int(H * 0.78),
    )
    # Sparkles bottom-right
    spark_box = (
        int(W * 0.88),
        int(H * 0.93),
        int(W * 0.98),
        int(H * 0.99),
    )

    assets = {}
    assets["hero_full"] = save_crop(img, hero_box, "hero-full.png")
    assets["earth"] = save_crop(img, earth_box, "earth-static.png")
    assets["about_band"] = save_crop(img, about_box, "about-band.png")

    cath = make_transparent_dark(img.crop(cath_box), threshold=22)
    cath_path = OUT_DIR / "catheter.png"
    cath.save(cath_path)
    assets["catheter"] = {
        "file": "/assets/catheter.png",
        "box": {
            "x": cath_box[0],
            "y": cath_box[1],
            "w": cath_box[2] - cath_box[0],
            "h": cath_box[3] - cath_box[1],
        },
    }

    spark = make_transparent_dark(img.crop(spark_box), threshold=40)
    # tighten spark crop
    bbox = spark.getbbox()
    if bbox:
        spark = spark.crop(bbox)
    spark_path = OUT_DIR / "sparkles.png"
    spark.save(spark_path)
    assets["sparkles"] = {"file": "/assets/sparkles.png", "box": {
        "x": spark_box[0], "y": spark_box[1],
        "w": spark_box[2] - spark_box[0], "h": spark_box[3] - spark_box[1],
    }}

    # Also export a cleaner hero plate: black space + earth with text painted out lightly
    # so HTML text can overlay deterministically.
    hero_clean = img.crop(earth_box).copy()
    draw = ImageDraw.Draw(hero_clean, "RGBA")
    hw, hh = hero_clean.size
    # Soft dark veil over upper text zone only
    for y in range(0, int(hh * 0.42)):
        alpha = int(210 * (1 - y / (hh * 0.42)))
        draw.line([(0, y), (hw, y)], fill=(0, 0, 0, alpha))
    hero_clean = hero_clean.filter(ImageFilter.GaussianBlur(0.3))
    hero_clean_path = OUT_DIR / "earth-hero-clean.png"
    # Re-merge veil properly
    base = img.crop(earth_box).convert("RGBA")
    veil = Image.new("RGBA", base.size, (0, 0, 0, 0))
    vd = ImageDraw.Draw(veil)
    for y in range(0, int(hh * 0.38)):
        a = int(185 * max(0, 1 - y / (hh * 0.38)))
        vd.line([(0, y), (hw, y)], fill=(0, 0, 0, a))
    veil = veil.filter(ImageFilter.GaussianBlur(6))
    cleaned = Image.alpha_composite(base, veil)
    cleaned.save(hero_clean_path)
    assets["earth_hero_clean"] = {"file": "/assets/earth-hero-clean.png"}

    colors = {
        "background": avg_color(img, (10, 10, 80, 80)),
        "background_bottom": avg_color(img, (10, H - 80, 80, H - 10)),
        "text": "#ffffff",
        "accent_blue": avg_color(img, (int(W * 0.45), int(H * 0.42), int(W * 0.55), int(H * 0.48))),
    }

    layout = {
        "design": {"width": W, "height": H, "file": "design.png"},
        "aspect_ratio": round(W / H, 4),
        "colors": colors,
        "typography": {
            "nav_left": "SensCardio Medical",
            "nav_right": "lluminating the Heart in 4D",
            "hero_title": "Next-Gen 4D-ICE Catheters: Redefining Electrophysiology and Structural Heart Care",
            "hero_debut": "Global Debut · Early 2027",
            "about_title": "ABOUT US",
            "about_body": "Founded in 2024, SensCardio Medical is a privately held, venture-backed medical device company based in Boston.",
            "contact": "Our team is expanding rapidly. If you would like to be a part of our innovative team, please contact us at info@senscardio.com.",
        },
        "sections": {
            "header": {"y_ratio": 0.0, "h_ratio": 0.06},
            "hero": {"y_ratio": 0.0, "h_ratio": 0.52},
            "about": {"y_ratio": 0.54, "h_ratio": 0.46},
        },
        "assets": assets,
        "notes": [
            "Static earth only — no globe.gl / no rotation",
            "All visual assets cropped from design.png",
            "Use serif for hero title / debut / ABOUT US; sans for nav and body",
        ],
    }

    out_json = ROOT / "layout_info.json"
    out_json.write_text(json.dumps(layout, ensure_ascii=False, indent=2), encoding="utf-8")
    print("wrote", out_json)
    for k, v in assets.items():
        print(f"  {k}: {v.get('file')}")


if __name__ == "__main__":
    main()
