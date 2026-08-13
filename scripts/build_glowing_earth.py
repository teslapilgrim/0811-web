"""Build public/assets/glowing-earth.png from a ready-made transparent Earth PNG.

Pipeline (no manual cutout):
  1. Download pngimg earth_PNG3 (Atlantic view) or reuse cached candidate
  2. Darken + soft cyan atmospheric rim
  3. Crop to northern dome with bottom alpha fade
  4. Write public/assets/glowing-earth.png
"""
from __future__ import annotations

import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public" / "assets"
CAND = OUT / "_candidates"
SRC_URL = "https://pngimg.com/uploads/earth/earth_PNG3.png"
CACHED = CAND / "pngimg_earth3.png"


def download_source() -> Path:
    CAND.mkdir(parents=True, exist_ok=True)
    if CACHED.exists() and CACHED.stat().st_size > 100_000:
        print("reuse", CACHED)
        return CACHED
    print("download", SRC_URL)
    urllib.request.urlretrieve(SRC_URL, CACHED)
    return CACHED


def process(src: Path) -> Image.Image:
    im = Image.open(src).convert("RGBA")
    arr = np.array(im).astype(np.float32)
    rgb, a = arr[:, :, :3], arr[:, :, 3]
    mask = a > 8
    rgb[mask] *= 0.55
    rgb[mask, 0] *= 0.85
    rgb[mask, 1] *= 0.90
    rgb[mask, 2] = np.minimum(255, rgb[mask, 2] * 1.05)

    alpha_img = Image.fromarray(a.astype(np.uint8), "L")
    dilated = alpha_img.filter(ImageFilter.MaxFilter(9))
    eroded = alpha_img.filter(ImageFilter.MinFilter(7))
    rim = np.array(dilated).astype(np.float32) - np.array(eroded).astype(np.float32)
    rim = np.clip(rim, 0, 255) / 255.0
    rim = rim * (a > 20).astype(np.float32)
    rim_img = Image.fromarray((rim * 255).astype(np.uint8), "L").filter(
        ImageFilter.GaussianBlur(6)
    )
    rim = np.array(rim_img).astype(np.float32) / 255.0

    out_glow = np.array(dilated).astype(np.float32) / 255.0
    out_glow = out_glow * (a < 200).astype(np.float32)
    out_glow_img = Image.fromarray((np.clip(out_glow, 0, 1) * 255).astype(np.uint8), "L").filter(
        ImageFilter.GaussianBlur(10)
    )
    out_glow = np.array(out_glow_img).astype(np.float32) / 255.0

    glow_strength = rim * 0.85
    rgb[:, :, 0] = np.clip(rgb[:, :, 0] + glow_strength * 40, 0, 255)
    rgb[:, :, 1] = np.clip(rgb[:, :, 1] + glow_strength * 140, 0, 255)
    rgb[:, :, 2] = np.clip(rgb[:, :, 2] + glow_strength * 255, 0, 255)

    a = np.maximum(a, out_glow * 180)
    rgb[:, :, 0] = np.where(out_glow > 0.05, np.maximum(rgb[:, :, 0], out_glow * 60), rgb[:, :, 0])
    rgb[:, :, 1] = np.where(out_glow > 0.05, np.maximum(rgb[:, :, 1], out_glow * 160), rgb[:, :, 1])
    rgb[:, :, 2] = np.where(out_glow > 0.05, np.maximum(rgb[:, :, 2], out_glow * 255), rgb[:, :, 2])

    full = Image.fromarray(np.dstack([rgb, a]).astype(np.uint8), "RGBA")

    # Northern dome crop (show upper arc only, like 静态图)
    carr = np.array(full)
    alpha = carr[:, :, 3]
    ys, xs = np.where(alpha > 20)
    y0, y1 = int(ys.min()), int(ys.max())
    x0, x1 = int(xs.min()), int(xs.max())
    cy = (y0 + y1) / 2
    r = (y1 - y0) / 2
    top = max(0, int(y0 - 8))
    cut = int(cy + r * 0.08)
    crop = full.crop((0, top, full.width, cut))

    carr = np.array(crop).astype(np.float32)
    ch = carr.shape[0]
    fade_start = int(ch * 0.72)
    for y in range(fade_start, ch):
        t = (y - fade_start) / max(1, ch - fade_start - 1)
        carr[y, :, 3] *= 1.0 - t
    return Image.fromarray(carr.astype(np.uint8), "RGBA")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    src = download_source()
    result = process(src)
    out_path = OUT / "glowing-earth.png"
    result.save(out_path, optimize=True)
    (OUT / "glowing-earth.png.src").write_text(
        f"Source: {SRC_URL}\n"
        "License: CC BY-NC 4.0 (pngimg)\n"
        "Script: scripts/build_glowing_earth.py\n",
        encoding="utf-8",
    )
    print("wrote", out_path, result.size, "bytes", out_path.stat().st_size)
    alpha = result.split()[-1].getextrema()
    print("alpha extrema", alpha)


if __name__ == "__main__":
    main()
