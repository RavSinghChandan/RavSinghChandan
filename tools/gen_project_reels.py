"""Build one animated WebP slideshow per project from the portfolio screenshots.

The portfolio shows each project's walkthrough as a carousel. GitHub can't run
that script, so each carousel becomes an auto-advancing animated WebP.

Needs the portfolio checkout next to this repo (screenshots live in
portfolio-app/public). Usage: python3 tools/gen_project_reels.py
"""
import json
import os
import textwrap
import unicodedata

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "assets", "projects")
SRC = os.path.abspath(os.path.join(HERE, "..", "..", "portfolio-app", "public"))
DATA = json.load(open(os.path.join(HERE, "portfolio_demo.json"), encoding="utf-8"))
NAMES = {"01": "aura-with-rav", "02": "bench-resource-optimizer", "03": "agentic-growth-os",
         "04": "ai-content-factory", "05": "runbookai", "06": "universal-agent",
         "08": "aaina", "09": "poultry-360"}
W, H, CAP = 880, 495, 92
FONTS = ["/System/Library/Fonts/Helvetica.ttc", "/Library/Fonts/Arial.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]


def font(size, bold=False):
    for f in FONTS:
        if os.path.exists(f):
            try:
                return ImageFont.truetype(f, size, index=1 if bold and f.endswith(".ttc") else 0)
            except OSError:
                pass
    return ImageFont.load_default()


def clean(s):
    return "".join(c for c in s if unicodedata.category(c) not in ("So", "Sk", "Cs", "Mn") and ord(c) < 0x2190 or c in "—–→").strip()


def frame(step, n, total):
    im = Image.open(os.path.join(SRC, step["img"])).convert("RGB")
    scale = min(W / im.width, H / im.height)
    im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    canvas = Image.new("RGB", (W, H + CAP), (11, 11, 11))
    canvas.paste(im, ((W - im.width) // 2, (H - im.height) // 2))
    d = ImageDraw.Draw(canvas)
    d.rectangle([0, H, W, H + CAP], fill=(8, 8, 8))
    d.rectangle([0, H, W, H + 2], fill=(110, 198, 58))
    d.text((18, H + 12), f"{n}/{total}", font=font(15, True), fill=(110, 198, 58))
    d.text((64, H + 11), clean(step["label"]), font=font(17, True), fill=(240, 240, 240))
    y = H + 38
    for ln in textwrap.wrap(clean(step["caption"]), 112)[:3]:
        d.text((18, y), ln, font=font(14), fill=(167, 168, 170))
        y += 18
    # progress segments, like the portfolio
    seg = (W - 36) // total
    for i in range(total):
        d.rectangle([18 + i * seg, 4, 18 + (i + 1) * seg - 4, 7], fill=(110, 198, 58) if i == n - 1 else (40, 40, 40))
    return canvas


def main():
    for num, steps in DATA.items():
        frames = [frame(s, i + 1, len(steps)) for i, s in enumerate(steps)]
        path = os.path.join(OUT, f"{num}-{NAMES[num]}-demo.webp")
        frames[0].save(path, "WEBP", save_all=True, append_images=frames[1:], duration=2800, loop=0, quality=78, method=5)
        print(f"{os.path.basename(path)}: {len(frames)} frames, {os.path.getsize(path)//1024} KB")


if __name__ == "__main__":
    main()
