"""Screenshots every asset in banners.html with headless Chrome into branding/banners/ and branding/thumbnail/.

Also writes branding/branding_sheet.png for quick visual review.
Run after make_icon.py: python branding/source/render_banners.py
"""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
BRANDING = HERE.parent
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
ASSETS = {
    "banner": (800, 150, 2),
    "thumbnail": (460, 215, 1),
    "h_overview": (800, 46, 2),
    "h_loop": (800, 46, 2),
    "h_modes": (800, 46, 2),
    "h_mods": (800, 46, 2),
    "h_audio": (800, 46, 2),
    "h_faq": (800, 46, 2),
    "h_more": (800, 46, 2),
}

with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
    for name, (w, h, scale) in ASSETS.items():
        out = BRANDING / ("thumbnail" if name == "thumbnail" else "banners")
        out.mkdir(parents=True, exist_ok=True)
        target = out / f"{name}.png"
        subprocess.run(
            [
                CHROME,
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                f"--force-device-scale-factor={scale}",
                "--allow-file-access-from-files",
                f"--user-data-dir={profile}",
                "--virtual-time-budget=2000",
                f"--window-size={w},{max(h, 400)}",
                f"--screenshot={target}",
                f"{(HERE / 'banners.html').as_uri()}#{name}",
            ],
            check=True,
            capture_output=True,
            timeout=90,
        )
        with Image.open(target) as im:
            cropped = im.crop((0, 0, w * scale, h * scale))
            cropped.load()
        cropped.save(target, optimize=True)
        print("wrote", target.relative_to(BRANDING))

# Build a contact sheet for quick review
items = [
    BRANDING / "banners" / "banner.png",
    BRANDING / "banners" / "h_overview.png",
    BRANDING / "banners" / "h_loop.png",
    BRANDING / "banners" / "h_modes.png",
    BRANDING / "banners" / "h_mods.png",
    BRANDING / "banners" / "h_audio.png",
    BRANDING / "banners" / "h_faq.png",
    BRANDING / "banners" / "h_more.png",
    BRANDING / "thumbnail" / "thumbnail.png",
]
pad = 16
sheet_w = 1600
rows = []
for p in items:
    im = Image.open(p).convert("RGB")
    if im.width > sheet_w:
        im = im.resize((sheet_w, int(im.height * sheet_w / im.width)), Image.Resampling.LANCZOS)
    rows.append(im)

sheet_h = sum(r.height for r in rows) + pad * (len(rows) + 1)
sheet = Image.new("RGB", (sheet_w, sheet_h), (8, 20, 24))
y = pad
for r in rows:
    sheet.paste(r, (0, y))
    y += r.height + pad
sheet_path = BRANDING / "branding_sheet.png"
sheet.save(sheet_path, optimize=True)
print("wrote", sheet_path.relative_to(BRANDING))
