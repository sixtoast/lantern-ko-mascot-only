from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import csv
import math

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "mascot-assets"
OUT = ROOT / "derived-assets" / "contact-sheets"
OUT.mkdir(parents=True, exist_ok=True)

def font(size):
    for candidate in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                      "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf"):
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()

def checkerboard(size):
    bg = Image.new("RGB", size, "#dedbd7")
    d = ImageDraw.Draw(bg)
    tile = 18
    for y in range(0, size[1], tile):
        for x in range(0, size[0], tile):
            if (x // tile + y // tile) % 2:
                d.rectangle((x, y, x + tile - 1, y + tile - 1), fill="#c9c6c2")
    return bg

def make_sheet(paths, filename, columns=3):
    paths = [p for p in paths if p.exists()]
    tw, th, pad, label_h = 260, 260, 18, 34
    cw, ch = tw + pad * 2, th + label_h + pad * 2
    rows = math.ceil(len(paths) / columns)
    sheet = Image.new("RGB", (columns * cw + pad, rows * ch + pad), "#e8e5e1")
    draw = ImageDraw.Draw(sheet)
    for i, path in enumerate(paths):
        with Image.open(path) as source:
            im = source.convert("RGBA")
        im.thumbnail((tw - 16, th - 16), Image.Resampling.LANCZOS)
        x, y = pad + (i % columns) * cw, pad + (i // columns) * ch
        draw.rounded_rectangle((x, y, x + cw - 4, y + ch - 4), radius=10, fill="#f8f7f5")
        bg = checkerboard((tw, th))
        bg.paste(im, ((tw - im.width) // 2, (th - im.height) // 2), im)
        sheet.paste(bg, (x + pad, y + pad))
        draw.text((x + pad, y + th + pad + 3), path.stem, fill="#292624", font=font(19))
    sheet.save(OUT / filename, quality=94)

files = sorted(ASSETS.glob("*.png"))
make_sheet(files, "all-parts-contact-sheet.jpg", columns=5)

groups = {
    "face-details-contact-sheet.jpg": list(range(2198, 2227)),
    "head-hair-hood-contact-sheet.jpg": [2227, 2233, 2234, 2235, 2236, 2237, 2238, 2239, 2240],
    "clothing-accessories-contact-sheet.jpg": [2242, 2243, 2244, 2245, 2246, 2247, 2250],
    "hand-arm-contact-sheet.jpg": [2259, 2260, 2261, 2262, 2263, *range(2283, 2295)],
    "leg-boot-contact-sheet.jpg": list(range(2264, 2283)),
}
for filename, ids in groups.items():
    make_sheet([ASSETS / f"IMG_{n}.png" for n in ids], filename, columns=3)

# Dimensions plus visible-alpha bounds, retaining original file coordinates.
with (OUT / "asset-geometry.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["file", "width", "height", "alpha_left", "alpha_top", "alpha_right_exclusive", "alpha_bottom_exclusive", "visible_width", "visible_height"])
    for path in files:
        with Image.open(path) as source:
            im = source.convert("RGBA")
            alpha = im.getchannel("A")
            bbox = alpha.point(lambda v: 255 if v > 8 else 0).getbbox()
            if bbox:
                left, top, right, bottom = bbox
                writer.writerow([path.name, im.width, im.height, left, top, right, bottom, right-left, bottom-top])
            else:
                writer.writerow([path.name, im.width, im.height, "", "", "", "", 0, 0])

lines = ["# Source asset dimensions", "", "| File | Width | Height |", "|---|---:|---:|"]
for path in files:
    with Image.open(path) as im:
        lines.append(f"| `{path.name}` | {im.width} | {im.height} |")
(OUT / "source-dimensions.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

# Orientation comparison for the user-confirmed sideways-exported hair curl.
# Keep both rotations as labelled previews; neither is selected as canonical.
curl_path = ASSETS / "IMG_2239.png"
if curl_path.exists():
    with Image.open(curl_path) as source:
        original = source.convert("RGBA")
    variants = [
        ("Source export", original),
        ("90 degrees clockwise", original.rotate(-90, expand=True, resample=Image.Resampling.BICUBIC)),
        ("90 degrees counter-clockwise", original.rotate(90, expand=True, resample=Image.Resampling.BICUBIC)),
    ]
    tw, th, pad, label_h = 300, 300, 18, 42
    sheet = Image.new("RGB", (3 * (tw + 2 * pad) + pad, th + label_h + 2 * pad), "#e8e5e1")
    draw = ImageDraw.Draw(sheet)
    for i, (label, im) in enumerate(variants):
        im.thumbnail((tw - 20, th - 20), Image.Resampling.LANCZOS)
        bg = checkerboard((tw, th))
        bg.paste(im, ((tw - im.width) // 2, (th - im.height) // 2), im)
        x = pad + i * (tw + 2 * pad)
        sheet.paste(bg, (x + pad, pad))
        draw.text((x + pad, th + pad + 5), label, fill="#292624", font=font(17))
    sheet.save(OUT / "IMG_2239-orientation-comparison.jpg", quality=94)
    # Reference-matched orientation, saved as a derived asset only.
    original.rotate(-90, expand=True, resample=Image.Resampling.BICUBIC).save(
        OUT / "IMG_2239-derived-clockwise.png"
    )

print(f"Generated focused sheets, orientation comparison, and alpha geometry for {len(files)} PNG source parts.")
