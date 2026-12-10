# -*- coding: utf-8 -*-
"""og.png(1200x630) · apple-touch-icon.png 생성."""
from PIL import Image, ImageDraw, ImageFont

CREAM = (248, 244, 238)
PAPER = (255, 253, 249)
INK = (42, 35, 32)
INK2 = (93, 81, 74)
INK3 = (145, 130, 122)
GOLD = (176, 143, 87)
ROSE = (185, 119, 122)

SERIF_B = "/workspace/fonts/GowunBatang-Bold.ttf"
SERIF_R = "/workspace/fonts/GowunBatang-Regular.ttf"


def rounded(im, r):
    mask = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], radius=r, fill=255)
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.paste(im, (0, 0), mask)
    return out


def make_og(path="og.png"):
    W, H = 1200, 630
    og = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(og)
    # soft blobs
    for (cx, cy, r, col) in [(1080, 90, 300, (244, 227, 225)), (140, 600, 260, (240, 233, 222))]:
        layer = Image.new("RGB", (W, H), CREAM)
        ld = ImageDraw.Draw(layer)
        ld.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
        og = Image.blend(og, layer.filter(__import__("PIL.ImageFilter", fromlist=["ImageFilter"]).GaussianBlur(90)), 0.9)
    d = ImageDraw.Draw(og)

    f_kick = ImageFont.truetype(SERIF_R, 21)
    f_h = ImageFont.truetype(SERIF_B, 62)
    f_sub = ImageFont.truetype(SERIF_R, 26)
    f_small = ImageFont.truetype(SERIF_R, 21)

    d.text((80, 112), "2026 WINTER · LOOKBOOK & GOODS", font=f_kick, fill=GOLD)
    d.text((80, 160), "여리여리하게,", font=f_h, fill=INK)
    d.text((80, 240), "꾸안꾸로 입는 겨울", font=f_h, fill=INK)
    d.line([(84, 344), (188, 344)], fill=ROSE, width=3)
    d.text((80, 376), "똥머리모찌 · 보리랑치즈 · 눈꼬치 굿즈 28종", font=f_sub, fill=INK2)
    d.text((80, 418), "LUNEMOA 루네모아 × @atelier.dalbit", font=f_sub, fill=INK2)
    d.text((80, 516), "dandankong95.github.io/dandan-lookbook", font=f_small, fill=INK3)

    # collage right
    tiles = [("assets/p/26107685.webp", (742, 92), 236, 295, -2),
             ("assets/p/26099459.webp", (962, 214), 176, 220, 3),
             ("assets/p/26117944.webp", (800, 380), 196, 196, -1)]
    for src, (x, y), w, h, rot in tiles:
        im = Image.open(src).convert("RGB")
        im = im.resize((w, h), Image.LANCZOS)
        im = rounded(im, 18)
        im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
        shadow = Image.new("RGBA", (im.size[0] + 30, im.size[1] + 30), (0, 0, 0, 0))
        ds = ImageDraw.Draw(shadow)
        ds.rounded_rectangle([15, 15, im.size[0] + 14, im.size[1] + 14], radius=22, fill=(58, 44, 36, 26))
        shadow = shadow.filter(__import__("PIL.ImageFilter", fromlist=["ImageFilter"]).GaussianBlur(9))
        og.paste(shadow, (x - 15, y - 15), shadow)
        og.paste(im, (x, y), im)
    og.save(path, quality=92)
    print("saved", path, og.size)


def make_icon(path="apple-touch-icon.png"):
    S = 360
    im = Image.new("RGB", (S, S), INK)
    d = ImageDraw.Draw(im)
    d.ellipse([96, 96, 264, 264], fill=CREAM)
    d.ellipse([140, 84, 300, 244], fill=INK)
    im = rounded(im, 0)
    im.resize((180, 180), Image.LANCZOS).save(path)
    print("saved", path)


if __name__ == "__main__":
    make_og()
    make_icon()
