# Copyright (c) 2026 ItMeCasey Studios. All rights reserved.
"""Three icon options per mod, composed from the mods' own art. Run from anywhere; reads the repos, writes only here."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
S = 512
NEAREST = Image.Resampling.NEAREST

OA = ROOT / "OperatorsArmory/version-26.3/src/main/resources/assets/oa/textures/item/icon"
OT = ROOT / "OperatorsTheater/version-26.3/src/main/resources/assets/ot/textures"
LOOT = ROOT / "Loot-Assets/out/icons/128"
MED = ROOT / "Medical-Assets/out/icons/128"


def load(path):
    return Image.open(path).convert("RGBA")


def fit(art, size):
    art = art.crop(art.getbbox())
    scale = size / max(art.size)
    return art.resize((round(art.width * scale), round(art.height * scale)), NEAREST)


def frame(accent):
    """The dark beveled frame of the studio's icons, with a soft glow in the mod's color."""
    img = Image.new("RGBA", (S, S), (43, 40, 66, 255))
    d = ImageDraw.Draw(img)
    d.rectangle((16, 16, S - 17, S - 17), fill=(66, 62, 98, 255))
    d.rectangle((32, 32, S - 33, S - 33), fill=(20, 18, 32, 255))
    glow = Image.new("RGBA", (S, S))
    g = ImageDraw.Draw(glow)
    for i in range(12, 0, -1):
        r = i * 18
        g.ellipse((S / 2 - r, S / 2 - r, S / 2 + r, S / 2 + r), fill=accent + (9,))
    inner = (32, 32, S - 32, S - 32)
    img.alpha_composite(glow.crop(inner), (32, 32))
    return img


def put(img, art, dx=0, dy=0):
    x, y = (S - art.width) // 2 + dx, (S - art.height) // 2 + dy
    shadow = Image.new("RGBA", art.size, (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 130), mask=art.getchannel("A"))
    img.alpha_composite(shadow, (x + 12, y + 12))
    img.alpha_composite(art, (x, y))


sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "OperatorsArmory/scripts/guns"))
import draw as oa_draw
import parts as oa_parts


def gun(sample):
    """An assembled sample gun drawn by Armory's own renderer."""
    items = [(r[0], r[2], r[5]) for r in oa_parts.assemble(oa_parts.SAMPLES[sample])]
    pixels = oa_draw.render(items, oa_draw.view(0, 0, 45), 8, (900, 900), (0, 0, -8))
    return Image.fromarray(pixels, "RGBA")


def guns(accent, items):
    img = frame(accent)
    for sample, size, dx, dy in items:
        put(img, fit(gun(sample), size), dx, dy)
    return img


def flare():
    """An original 32 x 32 extraction flare."""
    art = Image.new("RGBA", (32, 32))
    d = ImageDraw.Draw(art)
    for box, c in (((15, 2, 25, 11), (150, 40, 44)), ((10, 0, 19, 8), (110, 34, 44)), ((19, 6, 29, 14), (120, 36, 44)),
                   ((13, 8, 21, 15), (214, 60, 46)), ((14, 10, 19, 15), (245, 130, 50)), ((15, 12, 18, 15), (255, 222, 120))):
        d.ellipse(box, fill=c + (255,))
    d.line((5, 28, 14, 17), fill=(12, 11, 20, 255), width=8)
    d.line((6, 27, 14, 17), fill=(186, 48, 40, 255), width=4)
    d.line((8, 25, 10, 22), fill=(232, 224, 205, 255), width=4)
    d.line((14, 17, 16, 14), fill=(150, 150, 160, 255), width=5)
    for xy in ((23, 17), (9, 11), (21, 1), (27, 3), (12, 13)):
        d.point(xy, fill=(255, 200, 90, 255))
    img = frame((220, 80, 50))
    put(img, art.resize((416, 416), NEAREST))
    return img


def face(skin, size):
    """Front of a skin's head with its hat layer."""
    k = skin.width // 64
    head = skin.crop((8 * k, 8 * k, 16 * k, 16 * k))
    head.alpha_composite(skin.crop((40 * k, 8 * k, 48 * k, 16 * k)))
    return head.resize((size, size), NEAREST)


def single(accent, path, size=390):
    img = frame(accent)
    put(img, fit(load(path), size))
    return img


def group(accent, items):
    img = frame(accent)
    for path, size, dx, dy in items:
        put(img, fit(load(path), size), dx, dy)
    return img


def faces(accent, names):
    img = frame(accent)
    d = ImageDraw.Draw(img)
    for name, size, dx in names:
        x, y = (S - size) // 2 + dx, (S - size) // 2
        d.rectangle((x - 8, y - 8, x + size + 7, y + size + 7), fill=(12, 11, 20, 255))
        img.alpha_composite(face(load(OT / "entity" / name / "1.png"), size), (x, y))
    return img


def map_with_cross():
    img = frame((200, 60, 50))
    art = load(OT / "gui/map/factory.png")
    side = min(art.size)
    left, top = (art.width - side) // 2, (art.height - side) // 2
    img.alpha_composite(art.crop((left, top, left + side, top + side)).resize((416, 416), Image.Resampling.BOX), (48, 48))
    d = ImageDraw.Draw(img)
    for width, color in ((44, (12, 11, 20, 255)), (24, (222, 62, 46, 255))):
        d.line((176, 176, 336, 336), fill=color, width=width)
        d.line((336, 176, 176, 336), fill=color, width=width)
    return img


OLIVE, AMBER, RED, TEAL, GOLD, GREEN = (150, 170, 90), (220, 150, 60), (200, 70, 60), (70, 170, 180), (220, 180, 70), (90, 180, 110)

OPTIONS = {
    "armory": [
        ("A rifle", guns(AMBER, [("iw4_rails", 430, 0, 0)])),
        ("B rifle and pistol", guns(OLIVE, [("zk47_modern", 390, 0, -35), ("m9c_full", 210, 80, 105)])),
        ("C pistol", guns(TEAL, [("m9c_full", 380, 0, 0)])),
    ],
    "exchange": [
        ("A money and watch", group(GOLD, [(LOOT / "bundle.png", 330, -40, 30), (LOOT / "gold_watch.png", 220, 100, -80)])),
        ("B golden duck", single(GOLD, LOOT / "golden_duck.png", 360)),
        ("C valuables", group(TEAL, [(LOOT / "gold_bar.png", 300, 0, 100), (LOOT / "gemstone.png", 200, -90, -70), (LOOT / "gold_ring.png", 190, 100, -70)])),
    ],
    "theater": [
        ("A flare", flare()),
        ("B marked map", map_with_cross()),
        ("C three enemies", faces(RED, [("stray", 176, -130), ("black_guard", 176, 130), ("foreman", 240, 0)])),
    ],
    "infirmary": [
        ("A surgery kit", single(RED, MED / "surgery_kit.png", 380)),
        ("B bandage and pen", group(TEAL, [(MED / "bandage.png", 270, -60, 50), (MED / "morphine_pen.png", 300, 80, -40)])),
        ("C supplies", group(GREEN, [(MED / "splint_kit.png", 250, -90, -80), (MED / "painkillers.png", 220, 100, -70), (MED / "water_bottle.png", 250, 0, 90)])),
    ],
}

font = ImageFont.load_default(size=22)
sheet = Image.new("RGB", (3 * 288 + 32, 4 * 320 + 16), (240, 240, 244))
draw = ImageDraw.Draw(sheet)
for row, (mod, options) in enumerate(OPTIONS.items()):
    out = HERE / mod / "icons"
    out.mkdir(parents=True, exist_ok=True)
    for column, (label, img) in enumerate(options):
        img.save(out / f"icon_{label[0]}_512.png")
        x, y = 24 + column * 288, 16 + row * 320
        sheet.paste(img.resize((264, 264), Image.Resampling.LANCZOS).convert("RGB"), (x, y))
        draw.text((x, y + 272), f"{mod.title()} {label}", fill=(20, 20, 30), font=font)
sheet.save(HERE / "icons_sheet.png")
print("ok")
