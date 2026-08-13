"""Retouch layered earth assets: remove baked checkerboard, fix catheter & sparkle."""
from __future__ import annotations

import subprocess
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public" / "assets"
OUT.mkdir(parents=True, exist_ok=True)
GIT = r"D:\Program Files\Git\bin\git.exe"


def git_blob(rev_path: str) -> bytes:
    return subprocess.check_output([GIT, "show", rev_path], cwd=str(ROOT))


def is_checker(r: int, g: int, b: int) -> bool:
    if max(r, g, b) - min(r, g, b) > 12:
        return False
    avg = (r + g + b) / 3
    return avg >= 195  # light gray / white tiles


def remove_all_checker(im: Image.Image) -> Image.Image:
    """Remove checkerboard anywhere (border flood + island scan)."""
    arr = np.array(im.convert("RGBA"))
    h, w = arr.shape[:2]
    rgb = arr[:, :, :3]
    checker = np.zeros((h, w), dtype=bool)
    for y in range(h):
        row = rgb[y]
        # vectorized-ish
        spread = row.max(axis=1) - row.min(axis=1)
        avg = row.mean(axis=1)
        checker[y] = (spread <= 12) & (avg >= 195)

    # Also classic dark checker for halo assets (dark gray / black tiles)
    dark_checker = np.zeros((h, w), dtype=bool)
    for y in range(h):
        row = rgb[y]
        spread = row.max(axis=1) - row.min(axis=1)
        avg = row.mean(axis=1)
        dark_checker[y] = (spread <= 18) & (avg <= 55)

    kill = checker | dark_checker

    # Dilate slightly to catch AA fringe of checker
    kill_img = Image.fromarray((kill.astype(np.uint8) * 255), "L").filter(
        ImageFilter.MaxFilter(3)
    )
    kill = np.array(kill_img) > 0

    # Do not kill colorful earth/glow when dilating: protect saturated pixels
    spread = rgb.max(axis=2).astype(np.int16) - rgb.min(axis=2).astype(np.int16)
    protect = spread > 25
    kill = kill & ~protect

    arr[kill, 3] = 0
    arr[kill, 0:3] = 0
    return Image.fromarray(arr, "RGBA")


def keep_sphere_and_glow(im: Image.Image) -> Image.Image:
    """Crop alpha to circular earth + atmospheric rim; drop upper junk."""
    arr = np.array(im.convert("RGBA"))
    h, w = arr.shape[:2]
    rgb = arr[:, :, :3].astype(np.int16)
    alpha = arr[:, :, 3]
    spread = rgb.max(axis=2) - rgb.min(axis=2)
    avg = rgb.mean(axis=2)
    b, r, g = rgb[:, :, 2], rgb[:, :, 0], rgb[:, :, 1]

    # Earth/glow content (exclude remaining light checkers)
    is_blue = (b > r + 15) & (b > 50)
    is_earth = (spread > 20) & (avg < 230) & (alpha > 0)
    is_dark_earth = (avg < 55) & (spread < 30) & (alpha > 0)
    content = (is_blue | is_earth | is_dark_earth) & (alpha > 0)

    ys, xs = np.where(content)
    if len(xs) < 1000:
        return Image.fromarray(arr, "RGBA")

    # Prefer center of mass in lower 70% to avoid upper glow bias
    mask = ys > int(h * 0.25)
    xs2, ys2 = xs[mask], ys[mask]
    if len(xs2) < 500:
        xs2, ys2 = xs, ys
    cx = int(np.median(xs2))
    cy = int(np.median(ys2))
    dists = np.sqrt((xs2 - cx) ** 2 + (ys2 - cy) ** 2)
    r_body = float(np.percentile(dists, 94))
    r_keep = r_body * 1.12

    yy, xx = np.mgrid[:h, :w]
    dist = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    circle = dist <= r_keep

    # Soft alpha falloff outside body
    soft = np.clip((r_keep + 10 - dist) / 10.0, 0, 1)
    keep = circle & (content | is_blue)
    # fill interior of sphere even if dark
    interior = dist <= r_body * 0.98
    keep = keep | (interior & (alpha > 0) & ~((spread <= 12) & (avg >= 195)))

    out = arr.copy()
    out[~keep, 3] = 0
    out[~keep, 0:3] = 0
    rim = keep & (dist > r_keep - 10)
    out[rim, 3] = (out[rim, 3].astype(np.float32) * soft[rim]).astype(np.uint8)
    print(f"  sphere center=({cx},{cy}) r={r_body:.1f}")
    return Image.fromarray(out, "RGBA")


def fix_halo(im: Image.Image) -> Image.Image:
    arr = np.array(im.convert("RGBA"))
    r, g, b = arr[:, :, 0].astype(np.int16), arr[:, :, 1].astype(np.int16), arr[:, :, 2].astype(np.int16)
    # Keep luminous cyan/blue only
    keep = (b > r + 10) & (b > 30) & (b >= g - 8)
    # drop gray/black checker leftovers
    spread = np.maximum(np.maximum(r, g), b) - np.minimum(np.minimum(r, g), b)
    avg = (r + g + b) / 3
    keep = keep & ~((spread < 12) & (avg < 80))
    arr[~keep, 3] = 0
    arr[~keep, 0:3] = 0
    return Image.fromarray(arr, "RGBA")


def crop_catheter_from_design() -> Image.Image:
    design = Image.open(ROOT / "design.png").convert("RGBA")
    W, H = design.size
    # Short tip from design (known good band)
    crop = design.crop((int(W * 0.42), 3425, int(W * 0.58), 3495))
    a = np.array(crop)
    lum = a[:, :, :3].astype(np.int16).sum(axis=2)
    a[lum < 60, 3] = 0
    im = Image.fromarray(a, "RGBA")
    bb = im.getbbox()
    if bb:
        im = im.crop(bb)
    # tighten horizontal: drop long faint trail on left if any
    a = np.array(im)
    # find columns with strong content
    col = (a[:, :, 3] > 0).sum(axis=0)
    strong = np.where(col > a.shape[0] * 0.15)[0]
    if len(strong):
        x0 = max(0, strong[0] - 2)
        # keep only rightmost dense tip region (~55% of strong span from right)
        x1 = strong[-1] + 2
        span = x1 - x0
        x0 = max(x0, x1 - max(180, int(span * 0.55)))
        im = im.crop((x0, 0, min(im.width, x1), im.height))
    pad = Image.new("RGBA", (im.width + 16, im.height + 16), (0, 0, 0, 0))
    pad.paste(im, (8, 8), im)
    return pad


def make_sparkle() -> Image.Image:
    scale = 6
    W, H = 168 * scale, 156 * scale
    big = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)

    def star(cx, cy, r, fill):
        pts = []
        for i in range(8):
            ang = -np.pi / 2 + i * np.pi / 4
            rad = r if i % 2 == 0 else r * 0.34
            pts.append((cx + rad * np.cos(ang), cy + rad * np.sin(ang)))
        d.polygon(pts, fill=fill)

    star(54 * scale, 50 * scale, 38 * scale, (245, 245, 245, 255))
    star(112 * scale, 108 * scale, 30 * scale, (230, 230, 230, 255))
    # soft inner shade on lower star
    d.ellipse(
        [102 * scale, 98 * scale, 122 * scale, 118 * scale],
        fill=(25, 25, 25, 140),
    )
    return big.resize((168, 156), Image.Resampling.LANCZOS)


def main() -> None:
    # Restore pristine uploads from commit that first added them
    for name in ("glowing-earth.png", "earth-halo.png"):
        raw = git_blob(f"79c19bd:public/assets/{name}")
        (OUT / f"{name}.src").write_bytes(raw)
        print("restored", name)

    earth = Image.open(OUT / "glowing-earth.png.src")
    earth = remove_all_checker(earth)
    earth = keep_sphere_and_glow(earth)
    earth.save(OUT / "glowing-earth.png")
    print("wrote glowing-earth.png", earth.size)

    halo = Image.open(OUT / "earth-halo.png.src")
    halo = remove_all_checker(halo)
    halo = fix_halo(halo)
    halo.save(OUT / "earth-halo.png")
    print("wrote earth-halo.png", halo.size)

    cath = crop_catheter_from_design()
    # Prefer downloads tip if shorter/cleaner
    tip_path = Path(r"C:\Users\XCMG\Downloads\0811-web\images\catheter-device.png")
    if tip_path.exists():
        tip = Image.open(tip_path).convert("RGBA")
        tw, th = tip.size
        tip = tip.crop((int(tw * 0.62), 0, tw, th))
        ta = np.array(tip)
        lum = ta[:, :, :3].astype(np.int16).sum(axis=2)
        ta[lum < 45, 3] = 0
        tip = Image.fromarray(ta, "RGBA")
        bb = tip.getbbox()
        if bb:
            tip = tip.crop(bb)
        # use tip if reasonable
        if tip.width > 80:
            pad = Image.new("RGBA", (tip.width + 16, tip.height + 16), (0, 0, 0, 0))
            pad.paste(tip, (8, 8), tip)
            cath = pad
            print("catheter from downloads tip", cath.size)
        else:
            print("catheter from design", cath.size)
    cath.save(OUT / "catheter-icon.png")

    spark = make_sparkle()
    spark.save(OUT / "sparkle-icon.png")
    print("wrote sparkle-icon.png", spark.size)

    # cleanup temp
    for p in OUT.glob("*.src"):
        p.unlink()


if __name__ == "__main__":
    main()
