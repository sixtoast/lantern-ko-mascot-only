from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "mascot-assets"
OUT = ROOT / "derived-assets" / "contact-sheets"
OUT.mkdir(parents=True, exist_ok=True)

def font(size=18):
    for candidate in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                      "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf"):
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()

label_font = font(17)
small_font = font(13)
files = sorted(p for p in ASSETS.glob("*.png") if p.is_file())
thumb_w, thumb_h = 210, 220
label_h, pad = 30, 16
cols = 5
rows = math.ceil(len(files) / cols)
cell_w, cell_h = thumb_w + pad * 2, thumb_h + label_h + pad * 2
sheet = Image.new("RGB", (cols * cell_w + pad, rows * cell_h + pad), "#e8e5e1")
draw = ImageDraw.Draw(sheet)

for i, path in enumerate(files):
    im = Image.open(path).convert("RGBA")
    im.thumbnail((thumb_w, thumb_h), Image.Resampling.LANCZOS)
    x = pad + (i % cols) * cell_w
    y = pad + (i // cols) * cell_h
    draw.rounded_rectangle((x, y, x + thumb_w + pad * 2, y + thumb_h + label_h + pad), radius=10, fill="#f8f7f5")
    checker = Image.new("RGB", (thumb_w, thumb_h), "#d9d6d2")
    cd = ImageDraw.Draw(checker)
    tile = 16
    for yy in range(0, thumb_h, tile):
        for xx in range(0, thumb_w, tile):
            if (xx // tile + yy // tile) % 2:
                cd.rectangle((xx, yy, xx + tile, yy + tile), fill="#c8c5c1")
    px = (thumb_w - im.width) // 2
    py = (thumb_h - im.height) // 2
    checker.paste(im, (px, py), im)
    sheet.paste(checker, (x + pad, y + pad))
    draw.text((x + pad, y + thumb_h + pad + 4), path.stem, fill="#292624", font=label_font)

sheet.save(OUT / "all-parts-contact-sheet.jpg", quality=92)

# A compact source manifest makes later assembly transforms traceable.
lines = ["# Source asset dimensions", "", "| File | Width | Height |", "|---|---:|---:|"]
for path in files:
    with Image.open(path) as im:
        lines.append(f"| `{path.name}` | {im.width} | {im.height} |")
(OUT / "source-dimensions.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Generated contact sheet for {len(files)} PNG source parts.")
