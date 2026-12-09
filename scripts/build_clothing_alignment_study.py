from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "mascot-assets"
OUT = ROOT / "derived-assets" / "contact-sheets"
OUT.mkdir(parents=True, exist_ok=True)
REFERENCE = ASSETS / "FFD5239D-A706-4290-B3AC-A0350D98BBE2.jpeg"
W, H = 469, 725

# Provisional visual placement only. Layer order follows the user's confirmed
# construction notes: inner/back cape -> dress -> outer cape.
placements = [
    ("IMG_2242.png", (60, 366, 349, 247)),  # inner/back cape
    ("IMG_2250.png", (137, 350, 195, 236)), # dress
    ("IMG_2243.png", (49, 369, 371, 264)),  # outer cape panels
    ("IMG_2244.png", (143, 333, 184, 86)),  # ruffled collar
    ("IMG_2245.png", (175, 319, 119, 119)), # bow assembly
]

def alpha_crop(path):
    im = Image.open(path).convert("RGBA")
    bbox = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    if not bbox:
        raise ValueError(f"No visible pixels: {path}")
    return im.crop(bbox)

canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
for filename, (x, y, w, h) in placements:
    part = alpha_crop(ASSETS / filename).resize((w, h), Image.Resampling.LANCZOS)
    canvas.alpha_composite(part, (x, y))

# Checkerboard makes transparency visible.
bg = Image.new("RGB", (W, H), "#ddd9d5")
d = ImageDraw.Draw(bg)
for y in range(0, H, 18):
    for x in range(0, W, 18):
        if (x // 18 + y // 18) % 2:
            d.rectangle((x, y, x+17, y+17), fill="#c8c4c0")
bg_rgba = bg.convert("RGBA")
bg_rgba.alpha_composite(canvas)
bg = bg_rgba.convert("RGB")

ref = Image.open(REFERENCE).convert("RGB")
sheet = Image.new("RGB", (W*2 + 72, H + 92), "#25232a")
draw = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
except OSError:
    font = ImageFont.load_default()
draw.text((24, 18), "Original full-body reference", fill="white", font=font)
draw.text((W+48, 18), "Provisional clothing stack", fill="white", font=font)
sheet.paste(ref, (24, 56))
sheet.paste(bg, (W+48, 56))
sheet.save(OUT / "clothing-assembly-alignment-study.jpg", quality=94)
canvas.save(OUT / "clothing-assembly-provisional.png")
print("Generated provisional clothing stack. Placement and scale are estimates, not final registration.")
