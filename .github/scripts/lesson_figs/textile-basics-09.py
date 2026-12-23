# Figures for Textile Basics lesson 9 (Weaving basics: warp, weft and the loom).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-09.py
# Facts: Cotton Incorporated CottonWorks "Weaving" (five loom motions, heddles, harness, reed, weft insertion speeds:
# shuttle 180-220, projectile 300-550, rapier 350-600, air jet 600-1,200, water jet 800-1,200 per minute);
# NPTEL (primary and secondary motions); Wikipedia "Selvage".
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"
def line(pts, col, w=5): return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>'
def lead(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="5 5"/>'

# 1. Overview: side view of a loom
b = title("Inside a loom, seen from the side", "Warp travels from left to right and leaves the loom as fabric")
b += card(40, 135, 1120, 450)
b += g(150, 430, 1, beam(DENIM, 70)) + g(1050, 440, 1, beam(GREEN, 56))
b += line("150,360 250,330", DENIM) + line("250,330 450,250 850,330", DENIM) + line("250,330 520,410 850,330", SKY)
b += line("850,330 960,330 1050,384", GREEN, 10)
b += f'<circle cx="250" cy="340" r="12" fill="{GREY}" stroke="{INK}" stroke-width="3"/><circle cx="960" cy="345" r="12" fill="{GREY}" stroke="{INK}" stroke-width="3"/>'
b += g(450, 250, 1, harness(0, GREEN, -40, 210)) + g(520, 410, 1, harness(0, GREEN, -175, 50))
b += g(660, 330, 1, reed(170))
b += f'<circle cx="755" cy="330" r="12" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>'
b += label(150, 535, "Warp beam", 23, 800, DENIM) + label(150, 562, "holds the warp yarn", 17, 600, MUTED)
b += label(485, 535, "Harnesses with heddles", 23, 800, GREEN) + label(485, 562, "lift and lower the warp", 17, 600, MUTED)
b += label(300, 185, "Warp", 23, 800, DENIM) + label(300, 210, "held under tension", 17, 600, MUTED) + lead(310, 220, 345, 285)
b += label(604, 185, "Shed", 23, 800) + label(604, 210, "the open gap", 17, 600, MUTED) + lead(604, 220, 604, 322)
b += label(755, 185, "Weft", 23, 800, "#8a6d10") + label(755, 210, "crosses the shed", 17, 600, MUTED) + lead(755, 220, 755, 314)
b += label(700, 535, "Reed", 23, 800, RED) + label(700, 562, "pushes the weft in", 17, 600, MUTED) + lead(692, 512, 666, 442)
b += label(930, 260, "Woven fabric", 23, 800, GREEN) + lead(925, 272, 910, 318)
b += label(1040, 535, "Cloth roll", 23, 800, GREEN) + label(1040, 562, "winds up the fabric", 17, 600, MUTED)
b += label(1160, 650, "Simplified. Source: Cotton Incorporated", 14, 600, MUTED, "end")
save(D+"09-loom-overview.svg", canvas("How a loom works", b))

# 2. Warp and weft close-up
b = title("Warp goes long, weft goes across", "A close-up of the simplest woven fabric")
b += card(40, 135, 620, 450)
b += g(185, 240, 1, plain_weave(8, 6, 50, 26))
b += arrow(80, 540, 80, 200, 5, DENIM) + f'<text transform="translate(68,370) rotate(-90)" {FONT} font-size="20" font-weight="800" fill="{DENIM}" text-anchor="middle">fabric length</text>'
b += arrow(125, 178, 588, 178, 5, "#8a6d10") + label(360, 166, "fabric width", 20, 800, "#8a6d10")
b += f'<text transform="translate(636,370) rotate(-90)" {FONT} font-size="20" font-weight="800" fill="{INK}" text-anchor="middle">selvedge</text>'
b += label(360, 568, "The weft turns back at each edge on a shuttle loom", 17, 600, MUTED)
for y, c, n, t1, t2 in [(135, DENIM, "Warp", "Runs along the length of the fabric.", "One warp yarn is called an end."),
                        (290, GOLD, "Weft (or filling)", "Runs across the width of the fabric.", "One weft yarn is called a pick."),
                        (445, INK, "Selvedge", "The firm edge along each side that", "stops the fabric from unravelling.")]:
    b += card(690, y, 470, 140) + f'<rect x="690" y="{y}" width="12" height="140" rx="6" fill="{c}"/>'
    b += label(725, y+45, n, 27, 800, "#8a6d10" if c == GOLD else c, "start") + label(725, y+82, t1, 20, 600, INK, "start") + label(725, y+112, t2, 20, 600, INK, "start")
b += label(1160, 650, "Sources: Cotton Incorporated; Wikipedia", 14, 600, MUTED, "end")
save(D+"09-warp-and-weft.svg", canvas("Warp, weft and selvedge", b))

# 3. The five motions
b = title("The five motions of weaving", "Three steps repeat for every weft yarn, while two keep the warp and fabric moving")
def shed(rx, weft, new):
    s = line("-155,0 -80,-50 130,0", DENIM) + line("-155,0 -50,50 130,0", SKY) + line("130,0 165,0", GREEN, 10)
    s += g(-80, -50, .7, harness(0, GREEN, -30, 160)) + g(-50, 50, .7, harness(0, GREEN, -160, 30)) + g(rx, 0, .8, reed(130))
    return s + (f'<circle cx="{weft}" cy="0" r="10" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>' if new else "")
for i, (n, t1, t2, s) in enumerate([("Shedding", "Some warp yarns go up, others", "go down. A gap opens.", shed(20, 0, False)),
                                    ("Weft insertion (picking)", "One weft yarn is carried", "through the gap.", shed(20, 72, True)),
                                    ("Beat-up", "The reed pushes the new weft", "tight against the fabric.", shed(98, 119, True))]):
    x = 40 + i*380
    b += card(x, 132, 360, 318, top=DENIM) + step(x+36, 176, i+1, "", DENIM, 20) + label(x+66, 184, n, 22, 800, DENIM, "start")
    b += g(x+180, 285, 1, s) + label(x+180, 398, t1, 19, 600) + label(x+180, 425, t2, 19, 600)
for i, (x, n, t1, t2, c) in enumerate([(40, "Let-off", "The warp beam turns slowly", "and releases more warp.", DENIM), (610, "Take-up", "The cloth roll winds up the", "new fabric.", GREEN)]):
    b += card(x, 465, 550, 125, top=GREEN) + step(x+36, 528, i+4, "", GREEN, 20) + g(x+115, 530, .72, beam(c, 60))
    b += label(x+185, 509, n, 22, 800, GREEN, "start") + label(x+185, 540, t1, 19, 600, INK, "start") + label(x+185, 566, t2, 19, 600, INK, "start")
b += label(1160, 650, "Sources: Cotton Incorporated; NPTEL", 14, 600, MUTED, "end")
save(D+"09-five-motions.svg", canvas("The five loom motions", b))

# 4. Weft insertion systems
b = title("Five ways to carry the weft across", "Typical speed in picks (weft yarns) per minute")
b += card(40, 132, 1120, 458)
X = lambda v: 560 + v*0.46
for v in (0, 300, 600, 900, 1200):
    b += f'<line x1="{X(v)}" y1="160" x2="{X(v)}" y2="548" stroke="#e4e0d6" stroke-width="2"/>' + label(X(v), 575, f"{v:,}", 17, 700, MUTED)
for i, (n, t, lo, hi, c) in enumerate([("Shuttle", "a shuttle carries the yarn", 180, 220, BROWN), ("Projectile", "a small gripper is fired across", 300, 550, DENIM),
                                       ("Rapier", "a rod or tape carries the yarn", 350, 600, GREEN), ("Air jet", "blown across by compressed air", 600, 1200, SKY),
                                       ("Water jet", "carried by water, synthetics only", 800, 1200, MUTED)]):
    y = 195 + i*78
    if i: b += f'<line x1="65" y1="{y-39}" x2="1135" y2="{y-39}" stroke="#eee9dc" stroke-width="2"/>'
    b += f'<rect x="65" y="{y-22}" width="10" height="46" rx="5" fill="{c}"/>' + label(92, y, n, 25, 800, INK, "start") + label(92, y+25, t, 18, 600, MUTED, "start")
    b += f'<rect x="{X(lo):.0f}" y="{y-17}" width="{(hi-lo)*.46:.0f}" height="34" rx="8" fill="{c}"/>'
    b += f'<rect x="{X(hi)+8 if hi < 1200 else X(lo)-150:.0f}" y="{y-14}" width="142" height="30" fill="#fff"/>'
    if hi < 1200: b += label(X(hi)+14, y+8, f"{lo} to {hi}", 20, 800, INK, "start")
    else: b += label(X(lo)-14, y+8, f"{lo} to {hi:,}", 20, 800, INK, "end")
b += label(1160, 650, "Source: Cotton Incorporated (CottonWorks)", 14, 600, MUTED, "end")
save(D+"09-weft-insertion.svg", canvas("Weft insertion systems", b))
print("done")
