# Pictures for Textile Basics lesson 16 (Dyeing: fibre, yarn, fabric and garment dyeing).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-16.py
# Facts: INFLIBNET "Techniques for dyeing textiles" (stages, uses, pros and cons); INFLIBNET "Disperse and sulphur dyes";
# University of Bristol "Synthetic textile dyes"; Wikipedia "Dyeing" (dye classes); Green Chemistry 2002 (reactive dyeing: salt, alkali, wash-off).
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"
src = lambda t: label(1160, 650, t, 14, 600, MUTED, "end")
UND = "#f0e6cc"; UNL = "#a8946a"
sw = lambda c, size=92: f'<rect x="{-size/2}" y="{-size/2}" width="{size}" height="{size}" fill="{c}" stroke="{INK}" stroke-width="2" stroke-opacity=".45"/>'

# 1. Overview
b = title("Four stages where colour can go in", "The earlier you dye, the earlier you must decide the colour")
items = [("Fibre", "Before spinning", tuft(("#3a3f49", "#565c68")), heather(92), "Heather and melange", BROWN),
         ("Yarn", "Before weaving or knitting", g(-34, 0, .72, cone(DENIM)) + g(38, 0, .72, cone(RED)), check_cloth(size=92), "Stripes and checks", RED),
         ("Fabric", "Before cutting", g(18, 0, .85, roll(GREEN)), sw(GREEN), "Solid colours", GREEN),
         ("Garment", "After sewing", g(6, -8, .8, tshirt(SKY)), g(-24, 0, .36, tshirt(GOLD)) + g(30, 0, .36, tshirt(RED)), "Casual, quick colours", DENIM)]
for k, (n, when, pic, res, t, c) in enumerate(items):
    x = 40 + k*288; cx = x+128
    b += card(x, 135, 256, 465, top=c) + step(x+40, 182, k+1, "", c, 22) + label(x+74, 191, n, 28, 800, c, "start") + label(cx, 236, when, 18, 600, MUTED)
    b += g(cx, 318, 1, pic) + f'<line x1="{x+24}" y1="402" x2="{x+232}" y2="402" stroke="#e4e0d6" stroke-width="2"/>' + label(cx, 432, "Good for", 16, 700, MUTED)
    b += g(cx, 496, 1, res) + label(cx, 578, t, 20, 800)
    if k < 3: b += arrow(x+259, 318, x+283, 318, 4)
b += src("Source: INFLIBNET, Techniques for dyeing textiles")
save(D+"16-dyeing-stages.svg", canvas("Four stages of dyeing", b))

# 2. When is the colour decided?
b = title("When does the colour go in?", "The same steps, but the dyeing step moves")
rows = [("Heather T-shirt", "fibre dyed", ["Dye", "Spin", "Knit", "Cut and sew"], BROWN), ("Check shirt", "yarn dyed", ["Spin", "Dye", "Weave", "Cut and sew"], RED),
        ("Plain T-shirt", "fabric dyed", ["Spin", "Knit", "Dye", "Cut and sew"], GREEN), ("Washed-look tee", "garment dyed", ["Spin", "Knit", "Cut and sew", "Dye"], DENIM)]
for r, (n, s, st, c) in enumerate(rows):
    y = 140 + r*106; b += card(40, y, 1120, 92) + label(64, y+42, n, 23, 800, INK, "start") + label(64, y+69, s, 18, 700, c, "start")
    for k, t in enumerate(st):
        x = 290 + k*216; d = t == "Dye"
        b += f'<rect x="{x}" y="{y+18}" width="176" height="56" rx="12" fill="{c if d else UND}"/>' + label(x+(100 if d else 88), y+54, t, 22, 800, "#fff" if d else INK)
        if d: b += g(x+58, y+46, .24, drop("#fff"))
        if k < 3: b += arrow(x+180, y+46, x+211, y+46, 4)
b += arrow(290, 582, 1110, 582, 4, MUTED) + f'<rect x="425" y="566" width="550" height="32" fill="{PAPER}"/>' + label(700, 589, "Dyeing later = more time to choose the colour", 21, 800)
b += src("Simplified. Preparation and finishing steps are left out")
save(D+"16-when-colour-goes-in.svg", canvas("Where dyeing sits in the process", b))

# 3. Dye and fibre match
b = title("The dye must match the fibre", "Common partners. Other combinations also exist")
for k, (dye, fib, note, pic, c) in enumerate([
    ("Reactive dye", "Cotton", "Forms a strong chemical bond with the fibre", g(0, 4, .85, cotton()), GREEN),
    ("Disperse dye", "Polyester", "Often dyed under pressure at about 130°C", g(0, 0, .85, chips()), DENIM),
    ("Acid dye", "Wool, silk, nylon", "Used in an acidic dye bath", g(-6, 0, .85, sheep()), RED),
    ("Basic dye", "Acrylic", "Positive dye bonds to negative parts of the fibre", g(0, 0, 1, tuft(("#e9dff0", "#d3c2de", "#b9a3c9"))), BROWN)]):
    x = 40 + k*288; cx = x+128
    b += card(x, 135, 256, 455, top=c) + g(x+44, 186, .3, drop(c)) + label(x+72, 195, dye, 24, 800, c, "start")
    b += arrow(cx, 222, cx, 256, 4) + g(cx, 340, 1, pic) + label(cx, 456, fib, 25, 800) + wrap_label(cx, 496, note, 220, 19, 600, MUTED)
b += src("Sources: INFLIBNET; University of Bristol; Green Chemistry (2002); Wikipedia")
save(D+"16-dye-and-fibre.svg", canvas("Which dye for which fibre", b))

# 4. Reactive dyeing of cotton
b = title("How cotton is dyed with reactive dye", "Four simple stages in the dye machine")
def dots(pts, c=DENIM, r=6): return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y in pts)
fab = lambda c, line: f'<rect x="-45" y="-22" width="90" height="76" rx="4" fill="{c}" stroke="{line}" stroke-width="3"/>' + "".join(f'<path d="M-45,{y} H45" stroke="{line}" stroke-width="1.5" opacity=".5"/>' for y in (-7, 8, 23, 38))
out = [(-84,-32),(-66,-8),(-86,14),(-64,38),(-84,62),(-40,68),(0,70),(40,68),(84,60),(64,38),(86,14),(66,-8),(84,-34),(-34,-38),(10,-38),(44,-40)]
on = [(x, y) for y in (-12, 4, 20, 36, 48) for x in (-32, -11, 11, 32)]
S = [("Add dye", "Dye is mixed in the water", dye_tank(SKY, .45, fab(UND, UNL)+dots(out)), SKY),
     ("Add salt", "Salt helps the dye move to the cotton", dye_tank(SKY, .22, fab("#a9c3e2", DENIM)+dots(on)+dots(out[1::5])), DENIM),
     ("Add alkali", "Dye locks on to the fibre", dye_tank(SKY, .14, fab(DENIM, "#173a69")+dots(out[1::5])), GREEN),
     ("Wash off", "Loose dye is rinsed away", dye_tank("#cfeafa", .5, fab(DENIM, "#173a69")+"".join(g(x, y, .2, drop(SKY)) for x, y in ((-72,-20),(-72,32),(72,-20),(72,32)))), BROWN)]
for k, (n, t, pic, c) in enumerate(S):
    x = 40 + k*288; cx = x+128
    b += card(x, 135, 256, 420, top=c) + step(x+40, 184, k+1, "", c, 22) + label(x+74, 193, n, 26, 800, c, "start") + g(cx, 325, 1, pic) + wrap_label(cx, 464, t, 224, 21, 700)
    if k < 3: b += arrow(x+259, 325, x+283, 325, 4)
b += f'<circle cx="470" cy="588" r="7" fill="{DENIM}"/>' + label(488, 595, "= dye. Loose dye left on the fabric can bleed later", 19, 700, MUTED, "start")
b += src("Source: Green Chemistry (2002). Simplified")
save(D+"16-reactive-dyeing.svg", canvas("Reactive dyeing of cotton", b))
