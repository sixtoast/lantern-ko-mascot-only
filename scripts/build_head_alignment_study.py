from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "mascot-assets"
OUT = ROOT / "derived-assets" / "contact-sheets"
OUT.mkdir(parents=True, exist_ok=True)
REFERENCE = ASSETS / "FFD5239D-A706-4290-B3AC-A0350D98BBE2.jpeg"

# Provisional visible-alpha boxes measured by eye against the full-body reference.
# These are an alignment study, not final rig pivots or approved production coordinates.
W, H = 469, 725
placements = [
    ("IMG_2240.png", (107, 139, 255, 150)),   # rear bob, reduced to avoid excess length
    ("IMG_2233.png", (68, 22, 353, 264)),     # cat hood
    ("IMG_2234.png", (76, 79, 91, 105)),      # viewer-left ear
    ("IMG_2235.png", (298, 25, 99, 145)),     # viewer-right ear
    ("IMG_2227.png", (148, 115, 170, 155)),   # face base
    ("IMG_2236.png", (112, 126, 251, 157)),   # front bob
    ("IMG_2239.png", (187, 8, 88, 126)),      # clockwise-derived curl
]
face_details = [
    ("IMG_2198.png", (155, 148, 48, 51)),     # viewer-left open eye candidate
    ("IMG_2200.png", (263, 146, 48, 48)),     # viewer-right open eye candidate
    ("IMG_2202.png", (205, 202, 47, 15)),     # small open smile candidate
]

def alpha_crop(path):
    im = Image.open(path).convert("RGBA")
    bbox = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    if not bbox:
        raise ValueError(f"No visible pixels: {path}")
    return im.crop(bbox)

def paste_to_box(canvas, filename, box):
    x, y, w, h = box
    path = OUT / "IMG_2239-derived-clockwise.png" if filename == "IMG_2239.png" else ASSETS / filename
    part = alpha_crop(path).resize((w, h), Image.Resampling.LANCZOS)
    canvas.alpha_composite(part, (x, y))

def checker(size):
    bg = Image.new("RGB", size, "#ddd9d5")
    d = ImageDraw.Draw(bg)
    tile = 18
    for y in range(0, size[1], tile):
        for x in range(0, size[0], tile):
            if (x // tile + y // tile) % 2:
                d.rectangle((x, y, x+tile-1, y+tile-1), fill="#c8c4c0")
    return bg

if not REFERENCE.exists():
    raise FileNotFoundError("Full-body reference missing from mascot-assets")
ref = Image.open(REFERENCE).convert("RGB")
if ref.width != W:
    raise ValueError(f"Expected reference width {W}, got {ref.size}")

draft = Image.new("RGBA", (W, H), (0, 0, 0, 0))
for filename, box in placements:
    paste_to_box(draft, filename, box)
# Facial details are placed after the hair so their final scale and spacing can be judged.
for filename, box in face_details:
    paste_to_box(draft, filename, box)

panel_w, panel_h, margin, title_h = W, H, 24, 44
sheet = Image.new("RGB", (panel_w * 2 + margin * 3, panel_h + title_h + margin * 2), "#25232a")
draw = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
except OSError:
    font = ImageFont.load_default()
draw.text((margin, margin), "Original full-body reference", fill="#ffffff", font=font)
draw.text((margin * 2 + panel_w, margin), "Provisional head-layer study", fill="#ffffff", font=font)
sheet.paste(ref, (margin, margin + title_h))
bg = checker((W, H)).convert("RGBA")
bg.alpha_composite(draft)
sheet.paste(bg.convert("RGB"), (margin * 2 + panel_w, margin + title_h))
sheet.save(OUT / "head-assembly-alignment-study.jpg", quality=94)
draft.save(OUT / "head-assembly-provisional.png")
print("Generated a revised provisional head study with candidate eyes and mouth. Coordinates remain estimates.")
