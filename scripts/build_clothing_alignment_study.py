from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "mascot-assets"
OUT = ROOT / "derived-assets" / "contact-sheets"
OUT.mkdir(parents=True, exist_ok=True)
REFERENCE = ASSETS / "FFD5239D-A706-4290-B3AC-A0350D98BBE2.jpeg"
W, H = 469, 725

# Target regions are placement guides only. Each source part is now fitted
# INSIDE its guide while preserving its original aspect ratio. Never stretch
# an extracted alpha silhouette to an arbitrary width/height.
guides = [
    ("IMG_2242.png", (39, 405, 391, 278)),   # inner/back cape
    ("IMG_2250.png", (145, 397, 179, 215)),  # dress
    ("IMG_2243.png", (31, 402, 407, 282)),   # outer cape
    ("IMG_2244.png", (191, 370, 87, 49)),    # ruffled collar
    ("IMG_2245.png", (197, 367, 82, 78)),    # bow assembly
]

def alpha_crop(path):
    im = Image.open(path).convert("RGBA")
    bbox = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    if not bbox:
        raise ValueError(f"No visible pixels: {path}")
    return im.crop(bbox)

def fit_inside(part, guide):
    x, y, max_w, max_h = guide
    scale = min(max_w / part.width, max_h / part.height)
    width = max(1, round(part.width * scale))
    height = max(1, round(part.height * scale))
    fitted = part.resize((width, height), Image.Resampling.LANCZOS)
    # Centre inside guide; this keeps the guide useful without distorting art.
    px = x + (max_w - width) // 2
    py = y + (max_h - height) // 2
    return fitted, (px, py), (width, height)

canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
fit_log = []
for filename, guide in guides:
    part = alpha_crop(ASSETS / filename)
    fitted, pos, size = fit_inside(part, guide)
    canvas.alpha_composite(fitted, pos)
    fit_log.append(f"{filename}: guide={guide}; fitted={size}; position={pos}; source_visible={part.size}")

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

isolated = Image.alpha_composite(checker((W, H)).convert("RGBA"), canvas).convert("RGB")
overlay = Image.blend(ref, Image.alpha_composite(ref.convert("RGBA"), canvas).convert("RGB"), 0.5)

panel_w, panel_h, margin, title_h = W, H, 24, 44
sheet = Image.new("RGB", (panel_w * 3 + margin * 4, panel_h + title_h + margin * 2), "#25232a")
draw = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
except OSError:
    font = ImageFont.load_default()

for i, (label, image) in enumerate([
    ("Original reference", ref),
    ("Aspect-ratio-preserved stack", isolated),
    ("50% registration overlay", overlay),
]):
    x = margin + i * (panel_w + margin)
    draw.text((x, margin), label, fill="white", font=font)
    sheet.paste(image, (x, margin + title_h))

sheet.save(OUT / "clothing-assembly-alignment-study.jpg", quality=95)
canvas.save(OUT / "clothing-assembly-provisional.png")
(OUT / "clothing-fit-measurements.txt").write_text(
    "Aspect-ratio-preserving fit report. All positions and guide boxes remain provisional.\n"
    + "\n".join(fit_log) + "\n",
    encoding="utf-8",
)
print("Generated clothing study without distorting source-part aspect ratios.")
