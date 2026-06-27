from pathlib import Path
import sys

from PIL import Image, ImageDraw


source = Path(sys.argv[1])
output = Path(sys.argv[2])
paths = sorted(source.glob("*.png"), key=lambda path: int(path.stem.split("-")[-1]))
thumb_width = 360
padding = 24
label_height = 34
columns = 3
thumbs = []
for path in paths:
    image = Image.open(path).convert("RGB")
    height = round(image.height * thumb_width / image.width)
    thumbs.append((path.name, image.resize((thumb_width, height))))

rows = (len(thumbs) + columns - 1) // columns
cell_height = max(image.height for _, image in thumbs) + label_height
sheet = Image.new(
    "RGB",
    (columns * thumb_width + (columns + 1) * padding, rows * cell_height + (rows + 1) * padding),
    "#E7E8E3",
)
draw = ImageDraw.Draw(sheet)
for index, (name, image) in enumerate(thumbs):
    row, column = divmod(index, columns)
    x = padding + column * (thumb_width + padding)
    y = padding + row * cell_height
    sheet.paste(image, (x, y + label_height))
    draw.text((x, y + 6), name, fill="#23352F")

sheet.save(output)
