# Figures for Textile Basics lesson 4 (Wool, silk, linen and jute). Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-04.py
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"

# 1. Overview: four natural fibres
b = title("Four more natural fibres", "Two from animals, two from plant stems")
b += f'<rect x="40" y="140" width="550" height="40" rx="10" fill="{RED}"/>' + label(315, 168, "From animals: protein fibres", 21, 800, "#fff")
b += f'<rect x="610" y="140" width="550" height="40" rx="10" fill="{GREEN}"/>' + label(885, 168, "From plant stems: cellulose (bast) fibres", 21, 800, "#fff")
items = [("Wool", "sheep's fleece", sheep(), 0.75, "warm, springy,", "absorbs moisture", RED),
         ("Silk", "silkworm cocoon", cocoon(), 0.9, "smooth, shiny,", "one long filament", RED),
         ("Linen", "flax plant stem", flax(), 0.8, "strong, cool,", "great in summer", GREEN),
         ("Jute", "jute plant stem", jute(), 0.8, "strong, coarse,", "the \u2018golden fibre\u2019", GREEN)]
for i, (n, src, icon, sc, a1, a2, c) in enumerate(items):
    x = 175 + i*283
    b += card(x-128, 195, 256, 370, top=c)
    b += g(x, 310, sc, icon)
    b += label(x, 430, n, 30, 800) + label(x, 460, src, 18, 600, c)
    b += label(x, 505, a1, 17, 500, MUTED) + label(x, 530, a2, 17, 500, MUTED)
save(D+"04-four-natural-fibres.svg", canvas("Wool, silk, linen and jute", b))

# 2. Staple vs filament (cotton length from lesson 3, Cotton Incorporated; silk length FAO)
b = title("Staple fibres vs one long filament", "Most natural fibres are short pieces. Silk is the exception.")
b += card(40, 140, 1120, 190, top=GREEN)
b += label(70, 190, "Staple fibres", 26, 800, INK, "start") + label(70, 220, "short pieces, twisted", 17, 500, MUTED, "start") + label(70, 244, "together to make yarn", 17, 500, MUTED, "start")
b += label(70, 290, "Cotton, wool, linen, jute", 18, 700, GREEN, "start")
for k in range(5):
    for j in range(4):
        b += g(390 + j*190 + (k % 2)*40, 185 + k*25, 1, fibre(110 + (k*13 + j*7) % 30, BROWN if j % 2 else GREEN, 0, 4))
b += label(800, 318, "e.g. upland cotton: about 22 to 24 mm per fibre", 17, 700, MUTED)
b += card(40, 350, 1120, 230, top=RED)
b += label(70, 400, "Filament", 26, 800, INK, "start") + label(70, 430, "one continuous strand,", 17, 500, MUTED, "start") + label(70, 454, "unwound from a cocoon", 17, 500, MUTED, "start")
b += label(70, 500, "Silk (natural)", 18, 700, RED, "start")
b += g(380, 465, 0.75, cocoon())
pts = " ".join(f"{x:.0f},{465 + 40*math.sin((x-440)/38) * max(0.2, 1-(x-440)/900):.1f}" for x in range(440, 1131, 4))
b += f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="4"/>'
b += label(790, 560, "One cocoon gives about 600 to 1,500 metres of filament (FAO)", 19, 800, RED)
save(D+"04-staple-vs-filament.svg", canvas("Staple fibres vs filament", b))

# 3. Bast fibres: from stem to fibre (Alliance for European Flax-Linen & Hemp; FAO)
b = title("Linen and jute: fibre from the stem", "The fibre sits in a ring just under the skin of the stem")
b += card(40, 140, 280, 430)
b += g(180, 290, 1, stem_section())
b += label(180, 405, "Stem, cut across", 20, 800)
b += f'<circle cx="80" cy="445" r="9" fill="{GOLD}"/>' + label(98, 451, "fibre bundles", 16, 600, MUTED, "start")
b += f'<circle cx="80" cy="475" r="9" fill="#e9dcc0" stroke="{BROWN}" stroke-width="2"/>' + label(98, 481, "woody core", 16, 600, MUTED, "start")
b += f'<circle cx="80" cy="505" r="9" fill="#cfe3c0" stroke="{GREEN}" stroke-width="3"/>' + label(98, 511, "outer skin", 16, 600, MUTED, "start")
steps = [("Grow", "flax ~100 days", "jute ~120 days", GREEN),
         ("Ret", "microbes loosen", "the fibre", SKY),
         ("Separate", "flax: scutching", "jute: stripping", DENIM),
         ("Fibre", "linen yarn", "hessian, sacks", GOLD)]
for i, (n, l1, l2, c) in enumerate(steps):
    x = 425 + i*200
    b += card(x-85, 140, 170, 250, top=c)
    b += step(x, 190, str(i+1), "", c, 22)
    b += label(x, 260, n, 26, 800) + label(x, 300, l1, 16, 600, MUTED) + label(x, 324, l2, 16, 600, MUTED)
    if i < 3: b += arrow(x+87, 265, x+112, 265, 4)
b += card(340, 410, 380, 160, top=GREEN) + g(395, 490, 0.55, flax())
b += label(450, 460, "Flax (linen)", 22, 800, INK, "start") + label(450, 490, "dew retting in the field", 16, 500, MUTED, "start")
b += label(450, 516, "France, Belgium, Netherlands:", 16, 700, GREEN, "start") + label(450, 540, "about \u00be of long flax fibre", 16, 700, GREEN, "start")
b += card(740, 410, 420, 160, top=GOLD) + g(795, 490, 0.55, jute())
b += label(850, 460, "Jute", 22, 800, INK, "start") + label(850, 490, "stems soaked in water to ret", 16, 500, MUTED, "start")
b += label(850, 516, "India about 60%, Bangladesh", 16, 700, BROWN, "start") + label(850, 540, "about 30% of world jute (FAO)", 16, 700, BROWN, "start")
save(D+"04-bast-fibre-process.svg", canvas("Linen and jute from stem to fibre", b))

# 4. Comparison table
b = title("Which fibre for which product?", "A quick guide for merchandisers")
cols = [("Fibre", 150), ("Comes from", 320), ("Strong point", 545), ("Watch out for", 770), ("Typical products", 985)]
b += card(40, 135, 1120, 450)
b += f'<rect x="40" y="135" width="1120" height="54" rx="14" fill="{INK}"/>'
for t, x in cols: b += label(x, 170, t, 19, 800, "#fff")
rows = [("Wool", RED, "sheep's fleece", "warm, absorbs moisture", "felts if washed hot", "jumpers, suits, coats"),
        ("Silk", RED, "silkworm cocoon", "smooth, lustrous", "delicate, costly", "scarves, blouses, ties"),
        ("Linen", GREEN, "flax stem", "strong, cool to wear", "creases easily", "summer shirts, bedding"),
        ("Jute", GOLD, "jute stem", "strong, hard-wearing", "coarse, stiff", "sacks, bags, carpet backing")]
for r, (n, c, *vals) in enumerate(rows):
    y = 190 + r*98
    if r % 2: b += f'<rect x="42" y="{y}" width="1116" height="98" fill="#f7f4ec"/>'
    b += f'<rect x="70" y="{y+30}" width="160" height="40" rx="20" fill="{c}"/>' + label(150, y+57, n, 21, 800, "#fff")
    for (t, x), v in zip(cols[1:], vals): b += label(x, y+57, v, 18, 600)
save(D+"04-fibre-comparison.svg", canvas("Choosing wool, silk, linen or jute", b))
print("done")
