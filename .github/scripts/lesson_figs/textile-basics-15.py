# Pictures for Textile Basics lesson 15 (Pre-treatment: scouring, bleaching and mercerising).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-15.py
# Facts: NPTEL "Introduction" (typical cotton composition) and "Process sequence in pretreatment processing" (order of steps);
# CottonWorks "Dyeing preparation" (scour, bleach, kidney-bean to rounder section); INFLIBNET "Preparatory steps" (singeing, amylase desizing);
# DropletLab on AATCC TM79 (time until the drop no longer reflects light).
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"
src = lambda t: label(1160, 650, t, 14, 600, MUTED, "end")
GREIGE = ("#e6d6ae", "#d8c596", "#a8946a"); CREAMY = ("#f3ead2", "#e9dcbb", "#b9a87f"); WHITE = ("#ffffff", "#f1f4f8", "#aab3c0")

# 1. Overview
b = title("Pre-treatment: getting cotton ready for colour", "A common order for woven cotton. Mills can combine, move or skip some steps")
singe = (f'<rect x="-85" y="-22" width="170" height="16" rx="5" fill="{GREIGE[1]}" stroke="{GREIGE[2]}" stroke-width="3"/>'
         + "".join(f'<path d="M{x},-22 q{4 if k%2 else -4},-12 {8 if k%2 else -8},-22" stroke="{GREIGE[2]}" stroke-width="3" fill="none"/>' for k, x in enumerate(range(-76, 84, 15)))
         + "".join(g(x, 66, 1, flame()) for x in (-50, 0, 50)) + f'<rect x="-75" y="66" width="150" height="14" rx="5" fill="{GREY}"/>')
desize = ("".join(f'<rect x="-80" y="{y-13}" width="{w}" height="26" rx="11" fill="{SKY}" opacity=".4"/><rect x="-80" y="{y-6}" width="160" height="12" rx="6" fill="{GREIGE[1]}" stroke="{GREIGE[2]}" stroke-width="2"/>' for y, w in ((-50, 110), (-17, 90), (16, 70), (49, 50)))
          + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{SKY}" opacity=".7"/>' for x, y in ((48,-66),(66,-33),(38,0),(62,33),(20,34),(78,62),(-4,68))))
scour = cloth(*CREAMY, size=120) + g(56, 42, .5, drop())
bleach = cloth(*WHITE, size=130)
merc = cloth(*WHITE, size=100, n=5) + f'<path d="M-30,46 L22,-46 M-8,46 L44,-46" stroke="{GOLD}" stroke-width="7" opacity=".55"/>' + arrow(-56, 0, -88, 0, 4) + arrow(56, 0, 88, 0, 4)
items = [("Singe", "Burn off loose surface fibres", singe, RED), ("Desize", "Remove the coating added for weaving", desize, SKY),
         ("Scour", "Remove wax, pectin and dirt so water soaks in", scour, GREEN), ("Bleach", "Remove natural colour to get an even white base", bleach, DENIM),
         ("Mercerise", "Extra step: more shine, strength and colour", merc, BROWN)]
for k, (n, t, pic, c) in enumerate(items):
    x = 40 + k*228; cx = x+104
    b += card(x, 140, 208, 430, top=c) + step(cx, 186, k+1, "", c, 22) + g(cx, 310, 1, pic) + label(cx, 440, n, 27, 800, c) + wrap_label(cx, 476, t, 186, 19, 600)
b += src("Sources: NPTEL; CottonWorks; INFLIBNET")
save(D+"15-pretreatment-steps.svg", canvas("Five pre-treatment steps", b))

# 2. What is in raw cotton
b = title("What is inside raw cotton?", "About 94% is cellulose, the fibre we want. These are the typical other parts")
b += card(40, 132, 1120, 460)
b += bars([("Protein", "linked to the yellowish colour", 1.3, "1.3%", GOLD), ("Minerals", "depend on the soil", 1.2, "1.2%", GREY), ("Pectin", "the natural glue", .9, "0.9%", GREEN),
           ("Organic acids", "", .8, "0.8%", SKY), ("Wax", "keeps water out", .6, "0.6%", RED), ("Sugars", "", .3, "0.3%", BROWN)], 158, 70, 400, 640)
b += src("Source: NPTEL. Typical share of fibre weight; real cotton varies")
save(D+"15-raw-cotton.svg", canvas("What is in raw cotton", b))

# 3. Drop test
b = title("The water drop test", "A quick way to see whether scouring has worked")
for x, n, t, c, col in ((40, "Before scouring", "Wax keeps the water out. The drop sits on top like a bead.", RED, GREIGE), (610, "After good scouring", "The drop soaks in and spreads. The shine disappears.", GREEN, CREAMY)):
    cx = x+275
    b += card(x, 132, 550, 460, top=c) + label(cx, 184, n, 28, 800, c)
    b += "".join(f'<rect x="{x+45+k*46}" y="400" width="42" height="62" rx="14" fill="{col[k%2]}" stroke="{col[2]}" stroke-width="3"/>' for k in range(10))
    if c == RED:
        b += f'<path d="M{cx-52},397 C{cx-84},350 {cx-46},306 {cx},306 C{cx+46},306 {cx+84},350 {cx+52},397z" fill="{SKY}"/><ellipse cx="{cx-24}" cy="338" rx="15" ry="9" fill="#fff" opacity=".85" transform="rotate(-30 {cx-24} 338)"/>'
        b += f'<rect x="{x+42}" y="393" width="466" height="8" rx="4" fill="{GOLD}"/><path d="M{x+92},352 V388" stroke="{INK}" stroke-width="3"/>' + label(x+92, 342, "Wax", 21, 800, BROWN)
        b += label(cx+100, 340, "Shiny drop", 21, 800, DENIM, "start")
    else:
        b += "".join(f'<rect x="{x+45+k*46}" y="400" width="42" height="62" rx="14" fill="{SKY}" opacity="{o}"/>' for k, o in ((2,.25),(3,.5),(4,.75),(5,.75),(6,.5),(7,.25)))
        b += label(cx, 340, "Water spreads", 21, 800, DENIM) + arrow(cx-20, 372, cx-125, 372, 4, DENIM) + arrow(cx+20, 372, cx+125, 372, 4, DENIM)
    b += wrap_label(cx, 520, t, 470, 21, 700)
b += src("Sources: NPTEL; DropletLab on AATCC TM79. Simplified")
save(D+"15-drop-test.svg", canvas("Water drop test", b))

# 4. Mercerising
b = title("What mercerising does to a cotton fibre", "Strong caustic soda makes the fibre swell, while tension keeps it straight")
for y, n, t, c in ((132, "Normal cotton", "Flat, twisted ribbon. Light scatters, so it looks duller.", BROWN), (368, "Mercerised cotton", "Rounder and smoother. More light is reflected evenly, so it shines.", DENIM)):
    b += card(40, y, 1120, 222) + f'<rect x="40" y="{y}" width="10" height="222" rx="4" fill="{c}"/>' + label(76, y+44, n, 27, 800, c, "start") + wrap_label(76, y+80, t, 265, 19, 600, INK, "start")
    b += label(590, y+44, "Side view", 18, 700, MUTED) + label(985, y+44, "Cut end", 18, 700, MUTED)
b += g(590, 262, 1, ribbon_fibre(400, 60, 4))
b += f'<g transform="translate(985,262) rotate(-12)"><path d="M-68,-6 C-68,-46 -30,-42 0,-26 C30,-42 68,-46 68,-6 C68,36 34,44 0,44 C-34,44 -68,36 -68,-6z" fill="#f3ead2" stroke="{BROWN}" stroke-width="4"/><path d="M-36,4 Q0,20 36,4" stroke="{BROWN}" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
b += f'<rect x="390" y="470" width="400" height="58" rx="26" fill="#eef4fb" stroke="{DENIM}" stroke-width="3"/><rect x="412" y="482" width="356" height="10" rx="5" fill="#fff"/>'
b += arrow(384, 499, 352, 499, 4) + arrow(796, 499, 828, 499, 4) + label(590, 562, "Held under tension", 18, 700, MUTED)
b += f'<circle cx="985" cy="499" r="52" fill="#eef4fb" stroke="{DENIM}" stroke-width="4"/><circle cx="985" cy="499" r="5" fill="{DENIM}"/>'
b += src("Sources: CottonWorks; NPTEL. Simplified, not to scale")
save(D+"15-mercerising.svg", canvas("Cotton fibre before and after mercerising", b))
