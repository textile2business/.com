# Figures for Textile Basics lesson 10 (Common woven fabrics: plain, twill and satin).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-10.py
# Facts: Cotton Incorporated CottonWorks "Basic woven fabric designs" (1/1, 2/1, 3/1, 5-harness satin, drape, stability, snagging, oxford);
# US National Park Service "Weaving patterns" (minimum 2, 3 and 5 harnesses, shirts and bedsheets, denim indigo warp and white weft);
# Wikipedia "Twill" (durability, creasing, uses, wale reverses on the back), "Satin" (uses) and "Poplin".
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"
AMBER = "#8a6d10"
plain = lambda i, j: (i+j) % 2 == 0
twill21 = lambda i, j: (i+j) % 3 != 0
twill31 = lambda i, j: (i+j) % 4 != 0
satin5 = lambda i, j: (i-2*j) % 5 != 0
src = lambda t: label(1160, 650, t, 14, 600, MUTED, "end")

# 1. Overview: the three basic weaves
b = title("The three basic weaves", "Blue is the warp, gold is the weft")
for k, (n, t, up, l1, l2, l3, c) in enumerate([
    ("Plain", "over 1, under 1", plain, "Looks like a tiny chessboard", "Firm and very stable", "Shirts, bed sheets, canvas", DENIM),
    ("Twill", "shown: over 3, under 1", twill31, "Diagonal lines on the surface", "Strong, with better drape", "Jeans, chinos, workwear", GREEN),
    ("Satin", "shown: over 4, under 1", satin5, "Smooth and shiny, no lines", "Lovely drape, but can snag", "Blouses, evening wear, bedding", RED)]):
    x = 40 + k*380
    b += card(x, 132, 360, 460, top=c) + label(x+180, 180, n, 30, 800, c) + label(x+180, 208, t, 18, 600, MUTED)
    b += g(x+55, 226, 1, weave(up, 10, 9, 25, 19))
    b += label(x+180, 490, l1, 20, 700) + label(x+180, 522, l2, 20, 600) + label(x+180, 564, l3, 18, 700, c)
b += src("Sources: Cotton Incorporated; US National Park Service; Wikipedia")
save(D+"10-three-weaves.svg", canvas("Plain, twill and satin", b))

# 2. Floats: one warp yarn from the side
b = title("What is a float?", "One warp yarn seen from the side, passing over and under the weft yarns")
b += card(40, 132, 1120, 460)
for k, (n, t, o, c) in enumerate([("Plain 1/1", "no long floats", 1, DENIM), ("Twill 2/1", "floats over 2", 2, GREEN),
                                  ("Twill 3/1", "floats over 3", 3, GREEN), ("Satin 4/1", "floats over 4", 4, RED)]):
    y = 200 + k*100
    if k: b += f'<line x1="65" y1="{y-50}" x2="1135" y2="{y-50}" stroke="#eee9dc" stroke-width="2"/>'
    b += f'<rect x="65" y="{y-26}" width="10" height="52" rx="5" fill="{c}"/>' + label(92, y, n, 25, 800, c, "start") + label(92, y+26, t, 18, 600, MUTED, "start")
    b += g(330, y, 1, float_line(o, 1, 16, 52, 20, c, GOLD, 11))
b += label(600, 580, "The longer the float, the smoother and softer the fabric, but the easier it is to snag.", 19, 700)
b += src("Source: Cotton Incorporated")
save(D+"10-floats.svg", canvas("Floats in plain, twill and satin", b))

# 3. Denim: face and back of a 3/1 twill
b = title("Why jeans are blue outside and pale inside", "Denim as a 3/1 twill: indigo blue warp, white weft")
back = lambda i, j: not twill31(11-i, j)
WHITE = "#fbf8f0"
for x, n, up, t1, t2, c in [(40, "Outside (face)", twill31, "3 parts blue warp, 1 part white weft", "Here the lines rise to the right", DENIM),
                            (610, "Inside (back)", back, "3 parts white weft, 1 part blue warp", "The lines now rise to the left", MUTED)]:
    b += card(x, 132, 550, 460, top=c) + label(x+275, 180, n, 27, 800, c)
    b += g(x+125, 198, 1, f'<rect x="-2" y="-2" width="304" height="304" fill="{INK}"/>' + weave(up, 12, 12, 25, 20, DENIM, WHITE))
    b += label(x+275, 538, t1, 20, 700) + label(x+275, 570, t2, 19, 600, MUTED)
for x, d in ((217, 1), (983, -1)):
    b += f'<path d="M{x},455 L{x+140*d},315" stroke="{RED}" stroke-width="7" stroke-linecap="round"/><path d="M{x+153*d},302 L{x+146*d},332 L{x+123*d},309z" fill="{RED}"/>'
b += src("Sources: US National Park Service; Cotton Incorporated; Wikipedia")
save(D+"10-denim-face-back.svg", canvas("Right-hand twill denim", b))

# 4. Fabric names
b = title("Fabric names and the weave behind them", "Common fabrics you will see on a buyer's order")
X = (75, 330, 560); y0 = 132
b += card(40, y0, 1120, 460) + f'<rect x="40" y="{y0}" width="1120" height="50" rx="14" fill="{INK}"/>'
for x, t in zip(X, ("Fabric", "Weave", "What to look for")): b += label(x, y0+33, t, 21, 800, "#fff", "start")
for k, (n, w, t, c) in enumerate([
    ("Poplin", "Plain", "Strong plain weave, sometimes with a fine crosswise rib", DENIM),
    ("Canvas", "Plain", "Plain weave made in a heavy, sturdy fabric", DENIM),
    ("Oxford", "Plain (basket)", "Two warp yarns weave together as one", DENIM),
    ("Denim", "Twill, often 3/1", "Blue warp on the face, white weft inside", GREEN),
    ("Chino, gabardine", "Twill, often 3/1", "Clear diagonal lines, used for heavier trousers", GREEN),
    ("Herringbone", "Twill, zigzag", "The diagonal changes direction again and again", GREEN),
    ("Sateen", "Satin", "Smooth and shiny, usually made from cotton", RED)]):
    y = y0 + 90 + k*56
    if k: b += f'<line x1="65" y1="{y-35}" x2="1135" y2="{y-35}" stroke="#eee9dc" stroke-width="2"/>'
    b += label(X[0], y, n, 22, 800, INK, "start") + f'<circle cx="{X[1]+8}" cy="{y-7}" r="8" fill="{c}"/>' + label(X[1]+26, y, w, 20, 700, c, "start") + label(X[2], y, t, 20, 600, INK, "start")
b += src("Sources: Cotton Incorporated; Wikipedia")
save(D+"10-fabric-names.svg", canvas("Woven fabric names", b))
print("done")
