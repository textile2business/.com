"""Make a 1200x675 header picture for every post (topics from `hero_topics:`,
or picked by category when that line is missing).

Example front matter in a daily news post:
    hero_topics: [wages-pay, trade-data, eu-policy]
The names are files in assets/news/topics/ (without .jpg). The script builds
assets/news/headers/<post-file-name>.jpg from those illustrations plus the
date, and adds `hero:` and `hero_alt:` to the front matter. Posts that already
have `hero:` are skipped, so it is safe to run again.
"""
import os, re, sys, datetime
FM = ""
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
POSTS = os.path.join(ROOT, "_posts")
TOPICS = os.path.join(ROOT, "assets", "news", "topics")
OUT = os.path.join(ROOT, "assets", "news", "headers")
FONTS = os.path.join(ROOT, ".github", "fonts")
LOGO = os.path.join(ROOT, "assets", "img", "logo-512.png")
W, H, LEFT = 1200, 675, 430
# Used when a post has no hero_topics line
DEFAULTS = {
    "Industry News": ["trade-data", "shipping-exports", "retail-fashion"],
    "Sourcing Guides": ["garment-factory", "factory-safety", "shipping-exports"],
    "Bangladesh RMG": ["garment-factory", "workers", "trade-data"],
    "UK and EU Market": ["uk-market", "eu-policy", "retail-fashion"],
    "Sustainability": ["sustainability", "chemicals-compliance", "cotton"],
}


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def tile(name, w, h):
    im = Image.open(os.path.join(TOPICS, name + ".jpg")).convert("RGB")
    im = im.crop((0, 0, 1200, 610))  # drop the label strip
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def render(topics, date, title, path):
    img = Image.new("RGB", (W, H), "#1d3a6b")
    d = ImageDraw.Draw(img)
    for x in range(0, LEFT, 24):
        d.rectangle([x, 0, x + 11, H], fill="#24427a")
    rw = W - LEFT
    t = (topics * 3)[:3]
    img.paste(tile(t[0], rw, 405), (LEFT, 0))
    img.paste(tile(t[1], rw // 2 - 2, H - 409), (LEFT, 409))
    img.paste(tile(t[2], rw - rw // 2 - 2, H - 409), (LEFT + rw // 2 + 2, 409))
    d.rectangle([LEFT, 405, W, 409], fill="#fdfcf9")
    d.rectangle([LEFT + rw // 2 - 2, 409, LEFT + rw // 2 + 2, H], fill="#fdfcf9")
    d.rectangle([LEFT - 6, 0, LEFT, H], fill="#c9a227")
    logo = Image.open(LOGO).convert("RGBA").resize((86, 86))
    img.paste(logo, (44, 44), logo)
    d.text((146, 70), "Textile2Business", font=font("Inter-Bold.otf", 30), fill="#ffffff")
    if title.lower().startswith("top 10"):
        d.text((44, 210), "TODAY'S", font=font("Inter-SemiBold.otf", 30), fill="#c9a227")
        d.text((44, 245), "Top 10", font=font("Inter-Bold.otf", 92), fill="#ffffff")
        d.text((44, 355), "textile and", font=font("Inter-Bold.otf", 44), fill="#ffffff")
        d.text((44, 405), "garment news", font=font("Inter-Bold.otf", 44), fill="#ffffff")
    else:
        cat = re.search(r"^category:\s*(.+)$", FM, re.M)
        d.text((44, 190), (cat.group(1).strip().strip("\"'") if cat else "Textile2Business").upper(), font=font("Inter-SemiBold.otf", 26), fill="#c9a227")
        for size in range(46, 24, -2):
            tf = font("Inter-Bold.otf", size)
            lines = _wrap(d, title, tf, LEFT - 84)
            lh = int(size * 1.2)
            if len(lines) * lh <= 270:
                break
        y = 232
        for ln in lines:
            d.text((44, y), ln, font=tf, fill="#ffffff"); y += lh
    ds = date.strftime("%-d %B %Y")
    df = font("Inter-SemiBold.otf", 30)
    d.rounded_rectangle([44, 520, 44 + d.textlength(ds, font=df) + 40, 572], radius=26, fill="#b23a2e")
    d.text((64, 527), ds, font=df, fill="#ffffff")
    d.text((44, 610), "Illustrations: Textile2Business", font=font("Inter-SemiBold.otf", 18), fill="#aebbd6")
    img.save(path, "JPEG", quality=86, optimize=True, progressive=True)


def _wrap(d, text, f, width):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=f) <= width: line = t
        else: out.append(line); line = w
    return out + [line]


def main():
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for fn in sorted(os.listdir(POSTS)):
        p = os.path.join(POSTS, fn)
        text = open(p, encoding="utf-8").read()
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
        if not m:
            continue
        fm = m.group(1)
        ht = re.search(r"^hero_topics:\s*\[(.*?)\]", fm, re.M)
        if re.search(r"^hero:", fm, re.M):
            continue
        if ht:
            topics = [x.strip().strip("\"'") for x in ht.group(1).split(",") if x.strip()]
        else:  # no hero_topics: pick pictures that suit the post's section
            cm = re.search(r"^category:\s*(.+)$", fm, re.M)
            topics = DEFAULTS.get(cm.group(1).strip().strip("\"'") if cm else "", DEFAULTS["Industry News"])
        topics = [x for x in topics if os.path.exists(os.path.join(TOPICS, x + ".jpg"))] or ["trade-data"]
        dm = re.match(r"(\d{4})-(\d{2})-(\d{2})", fn)
        date = datetime.date(*map(int, dm.groups())) if dm else datetime.date.today()
        t = re.search(r"^title:\s*(.+)$", fm, re.M)
        title = t.group(1).strip().strip("\"'") if t else ""
        name = os.path.splitext(fn)[0] + ".jpg"
        global FM
        FM = fm
        render(topics, date, title, os.path.join(OUT, name))
        alt = f"Textile2Business header for {title}" if title else "Textile2Business header"
        text = text.replace(fm, fm + f"\nhero: /assets/news/headers/{name}\nhero_alt: \"{alt.replace(chr(34), '')}\"", 1)
        open(p, "w", encoding="utf-8").write(text)
        n += 1
        print("made", name)
    print(f"{n} header(s) made")


if __name__ == "__main__":
    sys.exit(main())
