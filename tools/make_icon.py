"""Icon: a continuous bass line with figured-bass numerals above it."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

S = 512  # draw large, downsample to 128 for smooth edges
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rounded_rectangle([0, 0, S - 1, S - 1], radius=96, fill="#1C1A1B")

# the line that keeps going: a slow wave across the whole square
pts = []
for i in range(0, S + 1, 4):
    x = i
    y = 330 + 38 * math.sin((i / S) * 2 * math.pi * 1.25 + 0.6)
    pts.append((x, y))
d.line(pts, fill="#FFC0CB", width=22, joint="curve")

# figured-bass numerals riding above the line
font = None
for name in ["georgiai.ttf", "georgia.ttf", "times.ttf", "arial.ttf"]:
    try:
        font = ImageFont.truetype(name, 92)
        break
    except OSError:
        continue
for x, top, bottom in [(110, "6", "4"), (300, "7", "5")]:
    d.text((x, 92), top, fill="#9DB4E0", font=font, anchor="mm")
    d.text((x, 182), bottom, fill="#9DB4E0", font=font, anchor="mm")

out = Path(__file__).resolve().parent.parent / "icon.png"
img.resize((128, 128), Image.LANCZOS).save(out)
print("wrote", out)
