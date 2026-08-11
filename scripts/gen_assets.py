"""Generate photorealistic Earth assets for SensCardio landing page."""
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
import math

# --- Globe from NASA Blue Marble (Western Hemisphere / Americas) ---
earth = Image.open("public/images/earth-na.jpg").convert("RGBA")
enh = ImageEnhance.Color(earth)
earth = enh.enhance(1.2)
enh = ImageEnhance.Contrast(earth)
earth = enh.enhance(1.12)
r, g, b, a = earth.split()
b = ImageEnhance.Brightness(b).enhance(1.25)
earth = Image.merge("RGBA", (r, g, b, a))

size = 2200
earth = earth.resize((size, size), Image.Resampling.LANCZOS)

mask = Image.new("L", (size, size), 0)
ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(1.5))

# Soft 3D shading
shade = Image.new("RGBA", (size, size), (0, 0, 0, 0))
sd = ImageDraw.Draw(shade)
for i in range(60):
    sd.ellipse([i, i, size - 1 - i, size - 1 - i], outline=(0, 0, 0, int(2 + i * 0.55)))
# Specular highlight
for i in range(80, 0, -1):
    alpha = int(18 * (i / 80))
    sd.ellipse(
        [size * 0.22 - i, size * 0.18 - i, size * 0.22 + i * 2.2, size * 0.18 + i * 1.6],
        fill=(180, 220, 255, alpha),
    )

globe = Image.new("RGBA", (size, size), (0, 0, 0, 0))
globe.paste(earth, mask=mask)
globe = Image.alpha_composite(globe, shade)

# Lat/long grid
grid = Image.new("RGBA", (size, size), (0, 0, 0, 0))
gd = ImageDraw.Draw(grid)
cx = cy = size / 2
R = size / 2 - 4
for i in range(-6, 7):
    y = cy + i * (R / 6.2)
    if abs(y - cy) >= R - 2:
        continue
    rx = math.sqrt(max(1.0, R * R - (y - cy) ** 2))
    gd.ellipse([cx - rx, y - 3, cx + rx, y + 3], outline=(90, 200, 255, 70), width=1)
for i in range(9):
    rx = R * abs(math.sin(math.pi * (i + 0.5) / 9))
    if rx < 30:
        continue
    gd.ellipse([cx - rx, cy - R, cx + rx, cy + R], outline=(70, 180, 255, 55), width=1)
gd.ellipse([3, 3, size - 4, size - 4], outline=(0, 210, 255, 160), width=3)

# Clip grid to circle
alpha = grid.split()[-1]
alpha = ImageChops.multiply(alpha, mask)
grid.putalpha(alpha)
globe = Image.alpha_composite(globe, grid)
globe.putalpha(mask)

# Atmosphere glow canvas
pad = 90
canvas = Image.new("RGBA", (size + pad * 2, size + pad * 2), (0, 0, 0, 0))
cd = ImageDraw.Draw(canvas)
for i, alpha in [(80, 18), (55, 28), (32, 45), (14, 70)]:
    cd.ellipse(
        [pad - i, pad - i, pad + size + i, pad + size + i],
        outline=(0, 130, 255, alpha),
        width=max(2, i // 10),
    )
canvas.paste(globe, (pad, pad), globe)
canvas.save("public/images/earth-globe.png", optimize=True)
print("earth-globe", canvas.size)

# Hero composite: half-earth rising, Americas visible, black space above
hero_w, hero_h = 1920, 1280
hero = Image.new("RGB", (hero_w, hero_h), (0, 0, 0))
scale = int(hero_w * 1.55)
g2 = canvas.resize((scale, scale), Image.Resampling.LANCZOS)
# Place so we see ~upper half of globe (N. Hemisphere / Americas)
gx = (hero_w - scale) // 2
gy = int(hero_h * 0.02)
# Convert with black bg
tmp = Image.new("RGBA", (hero_w, hero_h), (0, 0, 0, 255))
tmp.paste(g2, (gx, gy), g2)
hero = tmp.convert("RGB")
hero.save("public/images/earth-hero.jpg", quality=93)
print("earth-hero", hero.size)

# --- Catheter from design mockup ---
full = Image.open("public/images/full-ref.jpg")
# Locate catheter band between overview and careers
# Scan middle for bright horizontal device
band = full.crop((900, 2000, 3200, 2400))
# Tighten crop around non-black content
gray = band.convert("L")
bbox = None
# Find pixels brighter than threshold
pixels = gray.load()
bw, bh = gray.size
minx, miny, maxx, maxy = bw, bh, 0, 0
for y in range(bh):
    for x in range(bw):
        if pixels[x, y] > 40:
            minx = min(minx, x)
            maxx = max(maxx, x)
            miny = min(miny, y)
            maxy = max(maxy, y)
if maxx > minx:
    pad_x, pad_y = 40, 30
    cath = band.crop(
        (
            max(0, minx - pad_x),
            max(0, miny - pad_y),
            min(bw, maxx + pad_x),
            min(bh, maxy + pad_y),
        )
    )
    # Make near-black transparent for clean overlay
    cath_rgba = cath.convert("RGBA")
    datas = list(cath_rgba.getdata())
    new = []
    for px in datas:
        if px[0] < 18 and px[1] < 18 and px[2] < 18:
            new.append((0, 0, 0, 0))
        else:
            new.append(px)
    cath_rgba.putdata(new)
    cath_rgba.save("public/images/catheter.png")
    print("catheter", cath_rgba.size)
else:
    print("catheter bbox not found")

# Also crop from third ref image as fallback
ref3 = Image.open("public/images/catheter-ref.png").convert("RGBA")
rw, rh = ref3.size
# Middle strip with device + blue trail
c3 = ref3.crop((int(rw * 0.18), int(rh * 0.40), int(rw * 0.82), int(rh * 0.66)))
datas = list(c3.getdata())
new = []
for px in datas:
    if px[0] < 20 and px[1] < 20 and px[2] < 25:
        new.append((0, 0, 0, 0))
    else:
        new.append(px)
c3.putdata(new)
c3.save("public/images/catheter-trail.png")
print("catheter-trail", c3.size)
