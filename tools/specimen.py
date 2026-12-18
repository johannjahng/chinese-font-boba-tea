"""Draw docs/specimen.png, the sample the README shows, with the font tools/build.py built.

uv run python tools/specimen.py
"""

import pathlib

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONT = ROOT / "build" / "BobaTea-Regular.ttf"
OUT = ROOT / "docs" / "specimen.png"

TEA = (233, 216, 189)
BROWN = (74, 48, 34)
PEARL = (40, 26, 20)
LINES = [
    ("傳統中文", "珍珠奶茶要半糖少冰，粉圓Ｑ彈又有嚼勁。"),
    ("简体中文", "珍珠奶茶要半糖少冰，粉圆Q弹又有嚼劲。"),
    ("日本語", "タピオカミルクティーを、氷少なめで。"),
    ("한국어", "버블티는 얼음 적게, 당도 반으로 주세요."),
    ("English", "Boba tea, half sugar, less ice. 0123456789"),
]


def main() -> None:
    width, height, margin = 1600, 900, 96
    image = Image.new("RGB", (width, height), TEA)
    draw = ImageDraw.Draw(image)
    for x, y, r in ((1380, 150, 46), (1470, 230, 38), (1370, 280, 30), (1490, 110, 26)):
        draw.ellipse((x - r, y - r, x + r, y + r), fill=PEARL)
    title = ImageFont.truetype(FONT, 132)
    label = ImageFont.truetype(FONT, 34)
    text = ImageFont.truetype(FONT, 52)
    draw.text((margin, 70), "珍奶圓體", font=title, fill=PEARL)
    draw.text((margin + 4, 230), "Boba Tea · 珍奶圆体", font=label, fill=BROWN)
    y = 340
    for name, sample in LINES:
        draw.text((margin, y + 12), name, font=label, fill=BROWN)
        draw.text((margin + 230, y), sample, font=text, fill=PEARL)
        y += 104
    image.save(OUT, optimize=True)
    print(f"{OUT.name}: {OUT.stat().st_size // 1024} KiB")


if __name__ == "__main__":
    main()
