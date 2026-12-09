from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "mascot-assets"
OUT = ROOT / "derived-assets" / "contact-sheets"
OUT.mkdir(parents=True, exist_ok=True)
REFERENCE = ASSETS / "FFD5239D-A706-4290-B3AC-A0350D98BBE2.jpeg"
W, H = 469, 725

# Revised visible-alpha boxes, estimated against the supplied full-body reference.
# These are deliberately smaller for the collar/bow and wider/lower for the cape.
# They remain review coordinates, not approved rig transforms.
placements = [
    ("IMG_2242.png", (39, 405, 391, 278)),   # inner/back cape
    ("IMG_2250.png", (145, 397, 179, 215)),  # dress
    ("IMG_2243.png", (31, 402, 407, 282)),   # outer cape panels
    ("IMG_2244.png", (191, 370, 87, 49)),    # ruffled collar
    ("IMG_2245.png", (197, 367, 82, 78)),    # bow assembly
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

def checker(size):
    bg = Image.new("RGB", size, "#ddd9d5")
    d = ImageDraw.Draw(bg)
    tile = 18
    for y in range(0, size[1], tile):
        for x in range(0, size[0], tile):
            if (x // tile + y // tile) % 2:
                d.rectangle((x, y, x + tile - 1, y + tile - 1), fill="#c8c4c0")
    return bg

ref = Image.open(REFERENCE).convert("RGB")
if ref.size != (W, H):
    raise ValueError(f"Expected reference {(W, H)}, got {ref.size}")

# Half-opacity overlay is the useful registration check: misplaced edges remain visible.
overlay = ref.convert("RGBA")
overlay.alpha_composite(canvas, (0, 0))
overlay = Image.blend(ref, overlay.convert("RGB"), 0.5)

panel_w, panel_h, margin, title_h = W, H, 24, 44
sheet = Image.new("RGB", (panel_w * 3 + margin * 4, panel_h + title_h + margin * 2), "#25232a")
draw = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
except OSError:
    font = ImageFont.load_default()

panels = [
    ("Original reference", ref),
    ("Revised clothing stack", Image.alpha_composite(checker((W, H)).convert("RGBA"), canvas).convert("RGB")),
    ("50% registration overlay", overlay),
]
for i, (label, image) in enumerate(panels):
    x = margin + i * (panel_w + margin)
    draw.text((x, margin), label, fill="white", font=font)
    sheet.paste(image, (x, margin + title_h))

sheet.save(OUT / "clothing-assembly-alignment-study.jpg", quality=95)
canvas.save(OUT / "clothing-assembly-provisional.png")
print("Generated revised clothing scale/alignment study and 50% reference overlay. Coordinates remain estimates for visual review.")
