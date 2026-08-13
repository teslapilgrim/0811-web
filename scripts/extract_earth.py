"""Faithful extraction of Earth + atmospheric halo from 静态图.png.

Goal: pixel-faithful match to the original design, NOT a redrawn/procedural
atmosphere. The original was composited on a near-black background, so for
any glow pixel: result = foreground (screen/add blend over black == the
foreground itself). That means brightness IS the alpha, and dividing the
pixel by its own alpha ("unpremultiply") recovers the true saturated glow
color, which can be re-composited with `mix-blend-mode: screen` over ANY
background (our starry-night.png) and look identical to the original.

The overlaid headline text ("Global Debut..." / subtitle) sits above the
limb, in the dim outer sky. Rather than trying to pixel-perfectly repaint a
smooth gradient behind serif letters (fragile), we simply zero the halo's
alpha in that footprint with a soft feather — that area is already faint,
and our own starry-night.png shows through cleanly instead.

Outputs (same canvas / aligned for object-contain, bottom-anchored):
  public/assets/glowing-earth.png — opaque planet disk, original pixels
  public/assets/earth-halo.png    — true-alpha cyan atmosphere, screen-blend ready
"""
from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "静态图.png"
OUT = ROOT / "public" / "assets"

# Measured from 静态图.png (3820x4096):
#   hero/about boundary (sustained pure black) ~= y=2228..2236
Y0, Y1 = 760, 2236
OUT_W = 1920


def fit_circle(xs: np.ndarray, ys: np.ndarray) -> tuple[float, float, float]:
    A = np.column_stack([xs, ys, np.ones(len(xs))])
    c = xs.astype(np.float64) ** 2 + ys.astype(np.float64) ** 2
    sol, *_ = np.linalg.lstsq(A, c, rcond=None)
    cx, cy = sol[0] / 2, sol[1] / 2
    r = float(np.sqrt(max(sol[2] + cx * cx + cy * cy, 1.0)))
    return float(cx), float(cy), r


def ransac_circle(xs: np.ndarray, ys: np.ndarray, n_iter: int = 120) -> tuple[float, float, float]:
    rng = np.random.default_rng(7)
    best, best_n = None, -1
    idx = np.arange(len(xs))
    for _ in range(n_iter):
        pick = rng.choice(idx, size=3, replace=False)
        try:
            cx, cy, r = fit_circle(xs[pick], ys[pick])
        except Exception:
            continue
        if r < 800 or r > 3000:
            continue
        d = np.abs(np.sqrt((xs - cx) ** 2 + (ys - cy) ** 2) - r)
        n_in = int((d < 6.0).sum())
        if n_in > best_n:
            best_n = n_in
            inliers = d < 8.0
            best = fit_circle(xs[inliers], ys[inliers]) if inliers.sum() >= 8 else (cx, cy, r)
    return best if best else fit_circle(xs, ys)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    full = np.array(Image.open(SRC).convert("RGB"))
    band = full[Y0:Y1].copy()
    bh, bw = band.shape[:2]
    print(f"band {bw}x{bh} from y={Y0}:{Y1}")

    rch, gch, bch = [band[:, :, i].astype(np.float32) for i in range(3)]
    lum = 0.2126 * rch + 0.7152 * gch + 0.0722 * bch
    chroma = np.maximum(np.maximum(rch, gch), bch) - np.minimum(np.minimum(rch, gch), bch)
    cyan_score = np.clip(bch - rch, 0, 255)

    # --- Fit limb circle: brightest cyan ridge per column, lower half of band ---
    x_lo, x_hi = int(bw * 0.08), int(bw * 0.92)
    y_lo, y_hi = int(bh * 0.35), int(bh * 0.75)
    blur_c = cv2.GaussianBlur(cyan_score, (1, 21), 0)
    rim_x, rim_y = [], []
    for x in range(x_lo, x_hi, 3):
        col = blur_c[y_lo:y_hi, x]
        peak = int(np.argmax(col))
        if col[peak] < 40:
            continue
        rim_x.append(x)
        rim_y.append(y_lo + peak)
    xs = np.array(rim_x, dtype=np.float64)
    ys = np.array(rim_y, dtype=np.float64)
    cx, cy, rad = ransac_circle(xs, ys)
    print(f"limb circle cx={cx:.1f} cy={cy:.1f} R={rad:.1f}  top={cy - rad:.1f}  pts={len(xs)}")

    yy, xx = np.mgrid[:bh, :bw].astype(np.float32)
    dist = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    t = dist - rad  # 0 at limb, + outside (halo), - inside (disk)

    # --- Headline text mask: bright white glyphs above the limb ---
    title_y1 = int(min(bh, (cy - rad) + 40))
    white = (lum > 190) & (chroma < 45) & (yy < title_y1) & (yy > 0)
    white_u8 = white.astype(np.uint8) * 255
    white_u8 = cv2.morphologyEx(
        white_u8, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    )
    n, labels, stats, _ = cv2.connectedComponentsWithStats(white_u8, connectivity=8)
    text = np.zeros((bh, bw), dtype=np.uint8)
    for i in range(1, n):
        area = int(stats[i, cv2.CC_STAT_AREA])
        ww, hh = int(stats[i, cv2.CC_STAT_WIDTH]), int(stats[i, cv2.CC_STAT_HEIGHT])
        if area >= 20 and hh >= 5 and ww >= 4:
            text[labels == i] = 255
    print("text core px", int((text > 0).sum()), "title_y1", title_y1)

    # Generous dilation to also swallow the dark drop-shadow ring around letters
    text_wide = cv2.dilate(text, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))

    # Inpaint the FULL text footprint (not just the tiny disk sliver). Precision
    # doesn't need to be perfect here — the halo alpha is forced to ~0 in this
    # exact footprint below, so this fill only has to avoid extreme/blown-out
    # values that would corrupt the unpremultiply step at the feather boundary.
    inpainted = cv2.inpaint(band, text_wide, 10, cv2.INPAINT_TELEA)
    ir, ig, ib = [inpainted[:, :, i].astype(np.float32) for i in range(3)]

    # ================= EARTH DISK (opaque, faithful pixels) =================
    feather = 2.5
    body_a = np.clip((rad + 1.0 - dist) / feather, 0.0, 1.0)
    earth_rgba = np.zeros((bh, bw, 4), dtype=np.float32)
    earth_rgba[:, :, 0] = ir
    earth_rgba[:, :, 1] = ig
    earth_rgba[:, :, 2] = ib
    earth_rgba[:, :, 3] = body_a * 255.0

    # ================= HALO (true alpha via "unpremultiply over black") =================
    ambient = float(np.percentile(lum[: int(bh * 0.25)], 60))
    signal = np.clip(lum - ambient, 0, 255)
    halo_zone = t > -10.0
    signal = np.where(halo_zone, signal, 0.0)

    lo, hi = 6.0, 70.0
    a = np.clip((signal - lo) / (hi - lo), 0.0, 1.0)
    a = a ** 0.72
    a *= np.clip((260.0 - np.maximum(t, 0.0)) / 60.0, 0.0, 1.0)

    # Drop star-sized specks picked up inside the halo zone
    a_u8 = (a > 0.08).astype(np.uint8) * 255
    opened = cv2.morphologyEx(a_u8, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
    n2, lbl2, stats2, _ = cv2.connectedComponentsWithStats(opened, connectivity=8)
    keep_mask = np.zeros((bh, bw), dtype=bool)
    for i in range(1, n2):
        if stats2[i, cv2.CC_STAT_AREA] >= 90:
            keep_mask[lbl2 == i] = True
    a = np.where(keep_mask, a, 0.0)

    # Kill the headline-text footprint entirely (soft feather via distance transform)
    # so no ghost/shadow can ever show, regardless of residual pixel color there.
    not_text = (text_wide == 0).astype(np.uint8)
    dist_out = cv2.distanceTransform(not_text, cv2.DIST_L2, 5)
    text_suppress = np.clip(dist_out / 18.0, 0.0, 1.0)  # 0 inside mask -> 1 eighteen px out
    a *= text_suppress

    eps = 0.04
    unpre = np.stack([ir, ig, ib], axis=-1) / np.maximum(a, eps)[..., None]
    unpre = np.clip(unpre, 0, 255)
    cyan_bias = np.clip(cyan_score / 90.0, 0, 1)[..., None]
    target_cyan = np.array([70.0, 190.0, 255.0], dtype=np.float32)
    unpre = unpre * (1 - cyan_bias * 0.55) + target_cyan * (cyan_bias * 0.55)

    halo_rgba = np.zeros((bh, bw, 4), dtype=np.float32)
    halo_rgba[:, :, 0:3] = unpre
    halo_rgba[:, :, 3] = a * 255.0

    def to_png(arr: np.ndarray, name: str, alpha_blur: float) -> Image.Image:
        out = np.clip(arr, 0, 255).astype(np.uint8)
        im = Image.fromarray(out, "RGBA")
        rgb = im.convert("RGB")
        alpha = im.getchannel("A").filter(ImageFilter.GaussianBlur(alpha_blur))
        im = Image.merge("RGBA", (*rgb.split(), alpha))
        nh = int(round(im.height * (OUT_W / im.width)))
        im = im.resize((OUT_W, nh), Image.Resampling.LANCZOS)
        im.save(OUT / name, optimize=True)
        print("wrote", name, im.size, "alpha", im.getchannel("A").getextrema())
        return im

    earth_im = to_png(earth_rgba, "glowing-earth.png", alpha_blur=0.6)
    halo_im = to_png(halo_rgba, "earth-halo.png", alpha_blur=2.5)

    comb = Image.new("RGBA", earth_im.size, (0, 0, 0, 0))
    comb.alpha_composite(halo_im)
    comb.alpha_composite(earth_im)
    comb.save(OUT / "earth-combined.png", optimize=True)
    print("wrote earth-combined.png")

    hero_total_h = float(Y1)
    crop_h = float(Y1 - Y0)
    print(f"PROPORTIONS: crop_h/hero_h = {crop_h / hero_total_h:.4f}")
    print(f"aspect ratio (w/h) = {bw / bh:.4f}")


if __name__ == "__main__":
    main()
