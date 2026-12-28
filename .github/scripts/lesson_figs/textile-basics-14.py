# Pictures for Textile Basics lesson 14 (Denim: from indigo yarn to jeans).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-14.py
# Facts: Cotton Incorporated ISP-1010 "Denim Fabric Manufacturing" (indigo warp, undyed filling, 3-12 dips with skying, ring dyeing,
# size, twill weaves); Wikipedia "Indigo dye" (yellow leuco indigo turns blue in air); Textile World 2018 (singe, skew, shrink);
# Cotton Incorporated CottonWorks "Denim finishing" (rinse, stone, enzyme, laser); Wikipedia "Stone washing".
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"
src = lambda t: label(1160, 650, t, 14, 600, MUTED, "end")
WHITE = "#fbf8f0"; VAT = "#e3cf4a"; PALE = "#a9c6e4"
twill31 = lambda i, j: (i+j) % 4 != 0

# 1. Overview: six steps
b = title("From indigo yarn to jeans", "The six main steps, from left to right")
def dye():
    return (f'<path d="M-70,-5 V70 H70 V-5" fill="none" stroke="{INK}" stroke-width="5"/><rect x="-67" y="12" width="134" height="55" fill="{VAT}"/>'
            f'<path d="M-85,-50 H-45 V35 Q-45,50 -30,50 H10 Q25,50 25,35 V-55 H85" fill="none" stroke="{TAN}" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M25,5 V-55 H85" fill="none" stroke="{DENIM}" stroke-width="12" stroke-linejoin="round"/>')
size_ = "".join(f'<rect x="-80" y="{y-9}" width="160" height="18" rx="8" fill="{SKY}" opacity=".35"/><rect x="-80" y="{y-4}" width="160" height="8" rx="4" fill="{DENIM}"/>' for y in (-54, -27, 0, 27, 54))
wv = f'<rect x="-77" y="-77" width="154" height="154" fill="{INK}"/>' + g(-75, -75, 1, weave(twill31, 6, 6, 25, 20, DENIM, WHITE))
items = [("Dye the warp", "Lengthwise yarns are dipped in indigo", dye(), DENIM),
         ("Add size", "A protective coat helps the yarn survive weaving", size_, SKY),
         ("Weave", "Blue warp and undyed weft, usually in a twill", wv, GREEN),
         ("Finish", "Burn off fuzz, control twist and shrinkage", g(12, -5, .9, roll(DENIM)), BROWN),
         ("Cut and sew", "Panels, pockets, zip, button and rivets", jeans(DENIM, key="j1"), RED),
         ("Wash", "Fade and soften the finished jeans", jeans("#4a7ab5", "#e6f0fa", .9, "j2"), DENIM)]
for k, (n, t, pic, c) in enumerate(items):
    x = 40 + (k % 3)*380; y = 128 + (k//3)*240
    b += card(x, y, 360, 226, top=c) + step(x+38, y+44, k+1, "", c, 20)
    b += g(x+100, y+128, .8, pic) + label(x+188, y+78, n, 24, 800, c, "start") + wrap_label(x+188, y+110, t, 168, 19, 600, INK, "start")
b += src("Sources: Cotton Incorporated; Textile World")
save(D+"14-indigo-to-jeans.svg", canvas("Six steps from yarn to jeans", b))

# 2. Dip and sky
b = title("How indigo gets onto the yarn", "Dip in the dye bath, lift into the air, and repeat")
b += card(40, 132, 1120, 460)
shades = [WHITE, "#8fb3d9", "#4f7fb8", DENIM]
b += f'<path d="M60,262 H137" stroke="{TAN}" stroke-width="20"/><path d="M60,262 H137" stroke="{WHITE}" stroke-width="15"/>'
b += label(62, 228, "White yarn", 19, 800, INK, "start")
for k in range(3):
    x = 95 + k*345
    b += f'<path d="M{x},335 V500 H{x+180} V335" fill="none" stroke="{INK}" stroke-width="6"/><rect x="{x+3}" y="360" width="174" height="137" fill="{VAT}"/>'
    p = f"M{x+42},252 V440 H{x+138} V340"
    b += f'<path d="{p}" fill="none" stroke="{TAN}" stroke-width="20" stroke-linejoin="round"/><path d="M{x+42},252 V362" stroke="{shades[k]}" stroke-width="15"/><path d="M{x+42},360 V440 H{x+138} V340" fill="none" stroke="#f2e79a" stroke-width="15" stroke-linejoin="round"/>'
    b += f'<path d="M{x+138},345 V262 H{x+345+42 if k<2 else 1110}" fill="none" stroke="{shades[k+1]}" stroke-width="20" stroke-linejoin="round"/>'
    for rx, ry in ((x+42, 262), (x+138, 262), (x+42, 440), (x+138, 440)): b += f'<circle cx="{rx}" cy="{ry}" r="17" fill="{GREY}" stroke="{INK}" stroke-width="3"/>'
    b += label(x+90, 484, f"Dip {k+1}", 23, 800) + label(x+262 if k < 2 else x+252, 228, "In the air", 19, 800, DENIM)
b += label(600, 540, "In the bath the indigo is dissolved and yellow. In the air it takes up oxygen and turns blue.", 21, 700)
b += label(600, 572, "Three dips are shown. Mills typically use between 3 and 12, and more dips give a deeper blue.", 19, 600, MUTED)
b += src("Sources: Cotton Incorporated; Wikipedia")
save(D+"14-indigo-dipping.svg", canvas("Dipping yarn in indigo", b))

# 3. Ring dyeing
b = title("Why jeans fade", "The cut end of one indigo-dyed yarn, before and after wear or washing")
for x, n, t, worn, c in ((40, "New yarn", "Blue ring outside, white core inside", False, DENIM), (610, "Worn or washed yarn", "Some blue has rubbed off, so white shows", True, RED)):
    b += card(x, 132, 550, 460, top=c) + label(x+275, 184, n, 28, 800, c)
    b += g(x+190, 365, 1.95, indigo_yarn(70, 20, worn=worn)) + label(x+275, 558, t, 21, 700)
b += f'<path d="M430,268 L345,285" stroke="{INK}" stroke-width="3"/>' + label(440, 262, "Indigo", 21, 800, DENIM, "start") + label(440, 288, "ring", 21, 800, DENIM, "start")
b += f'<path d="M430,398 L262,375" stroke="{INK}" stroke-width="3"/>' + label(440, 394, "White", 21, 800, INK, "start") + label(440, 420, "cotton core", 21, 800, INK, "start")
b += f'<path d="M1000,226 L850,240" stroke="{INK}" stroke-width="3"/>' + label(1008, 224, "Rubbed", 21, 800, RED, "start") + label(1008, 250, "surface", 21, 800, RED, "start")
b += src("Source: Cotton Incorporated. Simplified, not to scale")
save(D+"14-ring-dyeing.svg", canvas("Ring dyeing and fading", b))

# 4. Washes
b = title("Four ways to finish a pair of jeans", "The same blue denim can end up looking very different")
wh = "".join(f'<path d="M{s*8},{-30+k*11} Q{s*28},{-32+k*11} {s*52},{-42+k*12}" stroke="#e6f0fa" stroke-width="3.5" fill="none" opacity=".85"/>' for s in (-1, 1) for k in range(4))
for k, (n, pic, how, res, c) in enumerate([
    ("Rinse wash", jeans("#1b3f74", key="w1"), "Washed and softened, with no rubbing step.", "Dark and clean", DENIM),
    ("Stone wash", jeans("#5b88bf", "#eef4fb", .95, "w2"), "Tumbled with pumice stones that rub off dye.", "Faded and soft", BROWN),
    ("Enzyme wash", jeans("#4a78b2", "#cfe0f2", .85, "w3"), "Enzymes loosen the dye, so fewer stones are needed.", "Faded, less damage than stones", GREEN),
    ("Laser", jeans("#2f5f9e", "#e6f0fa", .6, "w4", wh), "A computer-guided beam draws the worn pattern.", "Precise and repeatable", RED)]):
    x = 40 + k*285; cx = x+132
    b += card(x, 132, 265, 460, top=c) + label(cx, 184, n, 26, 800, c) + g(cx, 308, 1.12, pic)
    b += wrap_label(cx, 452, how, 240, 19, 600) + wrap_label(cx, 545, res, 240, 19, 800, c)
b += src("Sources: Cotton Incorporated; Wikipedia. Colours are examples")
save(D+"14-jeans-washes.svg", canvas("Common jeans washes", b))
