"""Generate assets/logo.svg, assets/print.png and assets/demo.gif (PIL)."""
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
BG, CARD, MOSS, CREAM, MUTED, LINE = (
    (16, 21, 14), (27, 36, 22), (143, 188, 106),
    (242, 232, 213), (168, 198, 134), (61, 74, 51))


def font(size, bold=False):
    names = (["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"] if bold
             else ["/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"])
    names.append("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    for n in names:
        if os.path.exists(n):
            return ImageFont.truetype(n, size)
    return ImageFont.load_default()


LOGO = """<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">
<rect width="256" height="256" rx="52" fill="#10150e"/>
<circle cx="128" cy="118" r="78" fill="none" stroke="#5d8a4a" stroke-width="7"/>
<circle cx="128" cy="118" r="54" fill="none" stroke="#8fbc6a" stroke-width="6"/>
<circle cx="128" cy="118" r="31" fill="none" stroke="#d9c9a3" stroke-width="6"/>
<path d="M128 196 L128 238 M104 238 L152 238" stroke="#f2e8d5" stroke-width="9" stroke-linecap="round"/>
<path d="M128 118 L162 84" stroke="#f2e8d5" stroke-width="8" stroke-linecap="round"/>
</svg>
"""

STEPS = ["Survey the stand", "Test the soil", "Choose native species",
         "Check permits", "Remove invasives", "Plant in the window"]


def frame(progress=1.0, w=1200, h=760):
    img = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(img)
    for y in range(90, h, 44):  # notebook ruling
        d.line([(0, y), (w, y)], fill=(24, 32, 20), width=1)
    d.text((56, 40), "ARA 1006 · FIELD NOTEBOOK", font=font(20), fill=MOSS)
    d.text((56, 72), "Forest Guide", font=font(58, True), fill=CREAM)
    d.text((58, 142), "A step-by-step trail for forest decisions.",
           font=font(24), fill=MUTED)
    for i, (label, val) in enumerate([("READINESS", "80/100"),
                                      ("SEEDLINGS", "4,401"),
                                      ("PER HECTARE", "1,667")]):
        x = 56 + i * 250
        d.rounded_rectangle([x, 196, x + 226, 300], 18, fill=CARD,
                            outline=LINE, width=2)
        d.text((x + 20, 214), val, font=font(42, True), fill=MOSS)
        d.text((x + 20, 266), label, font=font(17), fill=CREAM)
    shown = max(1, round(len(STEPS) * progress))
    d.rounded_rectangle([56, 332, w - 56, h - 48], 20, fill=CARD,
                        outline=LINE, width=2)
    d.text((88, 354), "Decision trail — restoration, 2.4 ha",
           font=font(26, True), fill=CREAM)
    for i, step in enumerate(STEPS[:shown]):
        y = 414 + i * 50
        d.ellipse([92, y, 128, y + 36], fill=(34, 48, 24), outline=MOSS, width=3)
        d.text((104, y + 6), str(i + 1), font=font(20, True), fill=CREAM)
        if i < shown - 1:
            d.line([(110, y + 38), (110, y + 50)], fill=MOSS, width=3)
        d.text((152, y + 4), step, font=font(25), fill=CREAM)
    return img


def main():
    os.makedirs(ASSETS, exist_ok=True)
    with open(os.path.join(ASSETS, "logo.svg"), "w", encoding="utf-8") as fh:
        fh.write(LOGO)
    frame(1.0).save(os.path.join(ASSETS, "print.png"))
    frames = [frame(p / 6) for p in range(1, 7)] + [frame(1.0)] * 3
    frames[0].save(os.path.join(ASSETS, "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=420, loop=0)
    print("assets: logo.svg print.png demo.gif")


if __name__ == "__main__":
    main()
