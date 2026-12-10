"""Make a 1080x1080 JPEG share image for every post in _posts that lacks one.

Saves assets/social/<post-file-name>.jpg and adds `image:` to the post's
front matter, so the RSS feed and link previews (Facebook, LinkedIn,
Instagram via Make) all use it. Safe to run again: posts that already
have an `image:` line are skipped.
"""
import os, re, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
POSTS = os.path.join(ROOT, "_posts")
OUT = os.path.join(ROOT, "assets", "social")
FONTS = os.path.join(ROOT, ".github", "fonts")
LOGO = os.path.join(ROOT, "assets", "img", "logo-512.png")

# Colour per section, matching the site's section art
COLOURS = {
    "Industry News": "#1d3a6b",
    "Sourcing Guides": "#8a6d2f",
    "Bangladesh RMG": "#006a4e",
    "UK and EU Market": "#7a2e3a",
    "Sustainability": "#3d6b4f",
}
SIZE = 1080


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def wrap(draw, text, fnt, width):
    words, lines, line = text.split(), [], ""
    for w in words:
        test = (line + " " + w).strip()
        if draw.textlength(test, font=fnt) <= width:
            line = test
        else:
            if line:
                lines.append(line)
            line = w
    if line:
        lines.append(line)
    return lines


def render(title, category, path):
    bg = COLOURS.get(category, "#1d3a6b")
    img = Image.new("RGB", (SIZE, SIZE), bg)
    d = ImageDraw.Draw(img)
    # subtle woven stripes
    for x in range(0, SIZE, 24):
        d.rectangle([x, 0, x + 11, SIZE], fill=_shade(bg, 10))
    # cream card
    m = 70
    d.rounded_rectangle([m, m, SIZE - m, SIZE - m], radius=18, fill="#fdfcf9")
    d.rectangle([m, SIZE - m - 18, SIZE - m, SIZE - m], fill="#c9a227")
    pad = m + 60
    # logo + site name
    logo = Image.open(LOGO).convert("RGBA").resize((110, 110))
    img.paste(logo, (pad, pad), logo)
    d.text((pad + 135, pad + 22), "Textile", font=font("Inter-Bold.otf", 50), fill="#1b1d22")
    tw = d.textlength("Textile", font=font("Inter-Bold.otf", 50))
    d.text((pad + 135 + tw, pad + 22), "2", font=font("Inter-Bold.otf", 50), fill="#b23a2e")
    tw2 = d.textlength("2", font=font("Inter-Bold.otf", 50))
    d.text((pad + 135 + tw + tw2, pad + 22), "Business", font=font("Inter-Bold.otf", 50), fill="#1b1d22")
    # category pill
    cf = font("Inter-SemiBold.otf", 34)
    cy = pad + 175
    cw = d.textlength(category.upper(), font=cf)
    d.rounded_rectangle([pad, cy, pad + cw + 44, cy + 62], radius=31, fill=bg)
    d.text((pad + 22, cy + 11), category.upper(), font=cf, fill="#ffffff")
    # title, shrink to fit
    maxw = SIZE - 2 * pad
    top, bottom = cy + 110, SIZE - m - 150
    for size in range(78, 38, -4):
        tf = font("Inter-Bold.otf", size)
        lines = wrap(d, title, tf, maxw)
        lh = int(size * 1.22)
        if len(lines) * lh <= bottom - top:
            break
    y = top
    for ln in lines:
        d.text((pad, y), ln, font=tf, fill="#1b1d22")
        y += lh
    # footer
    d.text((pad, SIZE - m - 110), "textile2business.com", font=font("Inter-SemiBold.otf", 36), fill="#5d6270")
    img.save(path, "JPEG", quality=88, optimize=True)


def _shade(hexc, amt):
    h = hexc.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return (min(255, r + amt), min(255, g + amt), min(255, b + amt))


def main():
    os.makedirs(OUT, exist_ok=True)
    changed = 0
    for fn in sorted(os.listdir(POSTS)):
        if not fn.endswith((".md", ".markdown", ".html")):
            continue
        p = os.path.join(POSTS, fn)
        text = open(p, encoding="utf-8").read()
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
        if not m:
            continue
        fm = m.group(1)
        if re.search(r"^image:", fm, re.M):
            continue
        t = re.search(r'^title:\s*(.+)$', fm, re.M)
        c = re.search(r'^category:\s*(.+)$', fm, re.M)
        title = t.group(1).strip().strip('"\'') if t else fn
        category = c.group(1).strip().strip('"\'') if c else "Industry News"
        name = os.path.splitext(fn)[0] + ".jpg"
        render(title, category, os.path.join(OUT, name))
        new_fm = fm + "\nimage: /assets/social/" + name
        text = text.replace(fm, new_fm, 1)
        open(p, "w", encoding="utf-8").write(text)
        changed += 1
        print("made", name)
    print(f"{changed} image(s) made")


if __name__ == "__main__":
    sys.exit(main())
