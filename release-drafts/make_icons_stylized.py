# Copyright (c) 2026 ItMeCasey Studios. All rights reserved.
"""Stylized icon options on a 64 x 64 pixel grid: A emblem, B poster, C badge. Reads make_icons.py for the mods' art."""
import math
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
src = (HERE / "make_icons.py").read_text(encoding="utf-8")
art = {"__file__": str(HERE / "make_icons.py")}
exec(src[:src.index("OLIVE, AMBER")], art)  # the loaders and the gun renderer, without the first set

N = 64
INK = (18, 14, 26, 255)
CREAM = (250, 238, 210, 255)
NEAREST, BOX = Image.Resampling.NEAREST, Image.Resampling.BOX


def rgba(c):
    return c if len(c) == 4 else c + (255,)


def new():
    return Image.new("RGBA", (N, N))


def mask_of(img):
    return img.getchannel("A").point(lambda a: 255 if a > 100 else 0)


def flat(mask, color):
    img = Image.new("RGBA", mask.size)
    img.paste(rgba(color), mask=mask)
    return img


def outline(img, color=INK, width=1):
    padded = Image.new("RGBA", (img.width + 2 * width, img.height + 2 * width))
    padded.paste(img, (width, width))
    img = padded
    grown = mask_of(img)
    for _ in range(width):
        grown = grown.filter(ImageFilter.MaxFilter(3))
    out = flat(grown, color)
    out.alpha_composite(img)
    return out


def shrink(src_img, size, colors=10, punch=1.35):
    """Art cut down to chunky pixels with hard edges and few colors."""
    src_img = src_img.crop(src_img.getbbox())
    k = size / max(src_img.size)
    small = src_img.resize((max(1, round(src_img.width * k)), max(1, round(src_img.height * k))), BOX)
    alpha = small.getchannel("A").point(lambda a: 255 if a > 90 else 0)
    rgb = ImageEnhance.Contrast(ImageEnhance.Color(small.convert("RGB")).enhance(punch)).enhance(1.2)
    rgb = rgb.quantize(colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGBA")
    rgb.putalpha(alpha)
    return rgb


def center(base, layer, dx=0, dy=0, shadow=3):
    x, y = (N - layer.width) // 2 + dx, (N - layer.height) // 2 + dy
    canvas = new()
    canvas.paste(layer, (x, y))
    if shadow:
        s = new()
        s.paste((0, 0, 0, 110), (shadow, shadow), mask_of(canvas))
        base.alpha_composite(s)
    base.alpha_composite(canvas)


def bands(top, bottom, steps=6):
    """A diagonal gradient in hard steps."""
    img = new()
    px = img.load()
    for y in range(N):
        for x in range(N):
            t = int((x + y) / (2 * N - 1) * steps) / (steps - 1)
            px[x, y] = tuple(round(a + (b - a) * min(t, 1)) for a, b in zip(top, bottom)) + (255,)
    return img


def rays(dark, light, count=14, cx=32, cy=32):
    img = new()
    px = img.load()
    for y in range(N):
        for x in range(N):
            a = math.atan2(y - cy, x - cx) / math.tau * count
            px[x, y] = rgba(light if int(math.floor(a)) % 2 else dark)
    return img


def border(img, color):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, N - 1, N - 1), outline=INK, width=2)
    d.rectangle((2, 2, N - 3, N - 3), outline=rgba(color))
    for x, y in ((0, 0), (N - 1, 0), (0, N - 1), (N - 1, N - 1)):
        img.putpixel((x, y), (0, 0, 0, 0))
    return img


def shape(points=None, box=None, color=CREAM):
    img = new()
    d = ImageDraw.Draw(img)
    if points:
        d.polygon(points, fill=rgba(color))
    else:
        d.ellipse(box, fill=rgba(color))
    return img


# ---- subjects -------------------------------------------------------------------------------------------------------

def rifle(sample, size, colors=8):
    return shrink(art["gun"](sample), size, colors)


def bullet(tip, case):
    img = Image.new("RGBA", (14, 40))
    d = ImageDraw.Draw(img)
    d.polygon([(6, 0), (7, 0), (11, 8), (12, 14), (1, 14), (2, 8)], fill=rgba(tip))
    d.rectangle((1, 15, 12, 35), fill=rgba(case))
    d.rectangle((3, 36, 10, 37), fill=rgba(tuple(v * 2 // 3 for v in case)))
    d.rectangle((1, 38, 12, 39), fill=rgba(case))
    d.rectangle((3, 3, 4, 33), fill=(255, 244, 200, 255))
    d.rectangle((10, 12, 12, 35), fill=rgba(tuple(v * 3 // 4 for v in case)))
    return img


def coin(r, face=(245, 190, 60), rim=(190, 120, 30)):
    img = Image.new("RGBA", (2 * r + 1, 2 * r + 1))
    d = ImageDraw.Draw(img)
    d.ellipse((0, 0, 2 * r, 2 * r), fill=rgba(rim))
    d.ellipse((3, 3, 2 * r - 3, 2 * r - 3), fill=rgba(face))
    d.arc((6, 6, 2 * r - 6, 2 * r - 6), 150, 290, fill=(255, 240, 170, 255), width=2)
    return img


def scrip(r):
    img = coin(r)
    d = ImageDraw.Draw(img)
    c = r
    d.line((c + 7, c - 8, c - 6, c - 8, c - 6, c, c + 6, c, c + 6, c + 8, c - 7, c + 8), fill=rgba((140, 82, 20)), width=4)
    d.line((c, c - 13, c, c + 13), fill=rgba((140, 82, 20)), width=2)
    return img


def smoke_flare():
    img = new()
    d = ImageDraw.Draw(img)
    for box, c in (((26, 22, 40, 36), (232, 70, 60)), ((32, 14, 50, 30), (206, 52, 62)), ((22, 8, 40, 24), (178, 40, 66)),
                   ((36, 2, 58, 22), (150, 32, 66)), ((18, 0, 34, 12), (120, 28, 64)), ((28, 26, 37, 35), (255, 150, 60)),
                   ((30, 29, 35, 34), (255, 232, 140))):
        d.ellipse(box, fill=rgba(c))
    d.line((14, 56, 30, 36), fill=INK, width=10)
    d.line((15, 55, 29, 37), fill=rgba((214, 52, 44)), width=6)
    d.line((19, 50, 23, 45), fill=CREAM, width=6)
    d.line((29, 37, 32, 33), fill=rgba((168, 170, 184)), width=7)
    return img


def gas_mask():
    img = new()
    d = ImageDraw.Draw(img)
    d.ellipse((12, 6, 51, 46), fill=rgba((74, 92, 74)))
    d.polygon([(16, 32), (47, 32), (41, 54), (22, 54)], fill=rgba((74, 92, 74)))
    d.arc((14, 8, 49, 44), 190, 300, fill=rgba((124, 146, 112)), width=3)
    for x in (16, 35):
        d.ellipse((x, 20, x + 12, 32), fill=INK)
        d.ellipse((x + 2, 22, x + 10, 30), fill=rgba((244, 164, 46)))
        d.line((x + 3, 26, x + 6, 23), fill=rgba((255, 236, 170)), width=2)
    d.ellipse((24, 36, 39, 51), fill=INK)
    d.ellipse((26, 38, 37, 49), fill=rgba((150, 156, 160)))
    for y in (41, 44, 47):
        d.line((28, y - 1, 35, y - 1), fill=INK)
    for x0, x1 in ((3, 15), (48, 60)):
        d.ellipse((x0, 38, x1, 52), fill=rgba((52, 60, 56)))
    return img


def cross(size, color, arm=None):
    arm = arm or size // 3
    img = Image.new("RGBA", (size, size))
    d = ImageDraw.Draw(img)
    a = (size - arm) // 2
    d.rectangle((a, 0, a + arm - 1, size - 1), fill=rgba(color))
    d.rectangle((0, a, size - 1, a + arm - 1), fill=rgba(color))
    return img


def pulse(img, y, color):
    ImageDraw.Draw(img).line([(2, y), (17, y), (22, y - 9), (29, y + 13), (35, y - 16), (41, y + 6), (45, y), (61, y)],
                             fill=rgba(color), width=2)


def body():
    """The mod's limb figure, with a hurt leg."""
    img = Image.new("RGBA", (34, 52))
    d = ImageDraw.Draw(img)
    ok, sore, bad = (120, 222, 140), (250, 196, 60), (236, 70, 66)
    for box, c in (((11, 0, 22, 11), ok), ((9, 13, 24, 25), ok), ((9, 27, 24, 33), sore), ((1, 13, 7, 33), ok),
                   ((26, 13, 32, 33), ok), ((9, 35, 15, 51), ok), ((18, 35, 24, 51), bad)):
        d.rectangle(box, fill=rgba(c))
        d.line((box[0], box[1], box[2], box[1]), fill=(255, 255, 255, 150))
    return img


# ---- icons ----------------------------------------------------------------------------------------------------------

def emblem(bg_top, bg_bottom, disc, subject, ring=CREAM, dy=0):
    """A: flat disc, hard rings, the subject breaking out of it."""
    img = bands(bg_top, bg_bottom)
    d = ImageDraw.Draw(img)
    d.ellipse((7, 7, 56, 56), fill=rgba(disc), outline=INK, width=5)
    d.ellipse((8, 8, 55, 55), outline=rgba(ring), width=3)
    center(img, subject, 0, dy)
    return border(img, ring)


def poster(dark, light, subject, trim, dy=0):
    """B: sunburst and a sticker with a thick cream edge."""
    img = rays(dark, light)
    center(img, outline(outline(subject, INK), CREAM, 2), 0, dy, 4)
    return border(img, trim)


def badge(bg, plate, subject, trim, dy=0):
    """C: a stitched patch, like a unit's shoulder badge."""
    img = bands(bg, tuple(v // 2 for v in bg))
    outer = [(32, 3), (59, 12), (56, 43), (32, 61), (7, 43), (4, 12)]
    inner = [(32, 8), (54, 15), (52, 41), (32, 55), (11, 41), (9, 15)]
    center(img, shape(outer, color=trim), shadow=2)
    d = ImageDraw.Draw(img)
    d.line(outer + outer[:1], fill=INK, width=2)
    d.polygon(inner, fill=rgba(plate))
    d.line(inner + inner[:1], fill=INK)
    for i in range(len(outer)):
        (ax, ay), (bx, by) = (((outer[j][0] + inner[j][0]) / 2, (outer[j][1] + inner[j][1]) / 2) for j in (i, (i + 1) % 6))
        for k in range(1, 8, 2):
            img.putpixel((round(ax + (bx - ax) * k / 8), round(ay + (by - ay) * k / 8)), INK)
    center(img, subject, 0, dy, 2)
    return border(img, trim)


def armory():
    silhouette = flat(mask_of(rifle("iw4_rails", 58)), INK)
    a = emblem((246, 160, 50), (150, 50, 40), (232, 118, 40), outline(silhouette, CREAM))
    b = poster((34, 62, 66), (48, 88, 86), rifle("zk47", 52), (244, 164, 46))
    crossed = new()
    for flip in (False, True):
        layer = new()
        r = outline(bullet((206, 110, 60), (232, 182, 70)))
        layer.paste(r, (25, 11))
        layer = layer.rotate(35 if flip else -35, NEAREST, center=(32, 31))
        crossed.alpha_composite(layer)
    c = badge((58, 74, 48), (38, 46, 36), crossed, (196, 170, 104))
    return a, b, c


def exchange():
    a = emblem((40, 150, 110), (14, 58, 66), (24, 92, 76), outline(scrip(19)), (250, 208, 90))
    b = poster((124, 36, 70), (164, 52, 82), shrink(art["load"](art["LOOT"] / "golden_duck.png"), 42, 9, 1.4), (250, 208, 90))
    stack = new()
    for y in (36, 29, 22):
        d = ImageDraw.Draw(stack)
        d.ellipse((17, y + 2, 47, y + 14), fill=INK)
        d.ellipse((17, y, 47, y + 10), fill=rgba((244, 190, 60)), outline=rgba((150, 90, 24)))
    d.ellipse((24, 24, 40, 30), outline=rgba((255, 236, 160)))
    up = shape([(32, 9), (44, 22), (36, 22), (36, 26), (28, 26), (28, 22), (20, 22)], color=(120, 232, 150))
    stack.alpha_composite(outline(up))
    c = badge((34, 52, 96), (24, 32, 60), stack, (250, 208, 90))
    return a, b, c


def theater():
    a = emblem((74, 42, 92), (20, 14, 40), (246, 190, 90), smoke_flare(), (255, 226, 150))
    b = poster((150, 48, 34), (190, 72, 40), outline(gas_mask()), (250, 208, 90))
    sight = new()
    d = ImageDraw.Draw(sight)
    d.ellipse((21, 18, 42, 37), fill=CREAM)
    d.rectangle((26, 33, 37, 43), fill=CREAM)
    for x in (24, 34):
        d.ellipse((x, 25, x + 6, 31), fill=INK)
    d.polygon([(31, 33), (32, 33), (34, 36), (29, 36)], fill=INK)
    for x in (29, 32, 35):
        d.line((x, 39, x, 43), fill=INK)
    d.ellipse((14, 13, 49, 48), outline=rgba((240, 66, 54)), width=2)
    for line in ((31, 9, 31, 17), (31, 45, 31, 52), (10, 30, 18, 30), (45, 30, 53, 30)):
        d.line(line, fill=rgba((240, 66, 54)), width=2)
    c = badge((120, 40, 40), (232, 120, 52), outline(sight), (60, 52, 66))
    return a, b, c


def infirmary():
    plus = outline(cross(34, (46, 170, 96), 14), CREAM, 2)
    a = bands((74, 196, 180), (22, 80, 110))
    d = ImageDraw.Draw(a)
    d.ellipse((7, 7, 56, 56), fill=rgba((236, 244, 236)), outline=INK, width=2)
    center(a, outline(plus), shadow=2)
    pulse(a, 34, INK)
    a = border(a, CREAM)
    b = poster((26, 40, 74), (36, 58, 98), outline(body()), (120, 222, 140))
    pen = shrink(art["load"](art["MED"] / "morphine_pen.png"), 40, 9, 1.4)
    kit = new()
    kit.paste(outline(cross(28, CREAM, 10)), (17, 16))
    layer = new()
    layer.paste(outline(pen), ((N - pen.width - 2) // 2, (N - pen.height - 2) // 2))
    kit.alpha_composite(layer)
    c = badge((30, 100, 70), (46, 150, 96), kit, CREAM[:3])
    return a, b, c


MODS = {"armory": armory, "exchange": exchange, "theater": theater, "infirmary": infirmary}
font = ImageFont.load_default(size=22)
sheet = Image.new("RGB", (3 * 288 + 32, 4 * 304 + 16), (236, 236, 242))
draw = ImageDraw.Draw(sheet)
for row, (mod, make) in enumerate(MODS.items()):
    for column, (letter, img) in enumerate(zip("ABC", make())):
        img.resize((512, 512), NEAREST).save(HERE / mod / "icons" / f"styled_{letter}_512.png")
        x, y = 24 + column * 288, 16 + row * 304
        big = img.resize((256, 256), NEAREST)
        sheet.paste(big, (x, y), big)
        draw.text((x, y + 264), f"{mod.title()} {letter}", fill=(20, 20, 30), font=font)
sheet.save(HERE / "icons_styled_sheet.png")
print("ok")
