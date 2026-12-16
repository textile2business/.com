# Figures for Textile Basics lesson 2. Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-02.py
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"

# 1. Fibre family tree (overview)
b = title("The fibre family tree", "Every fibre is either natural or man-made")
b += card(470, 135, 260, 64, fill=INK, stroke=INK) + label(600, 177, "Textile fibres", 26, 800, "#fff")
b += f'<path d="M600,199 V225 M300,225 H900 M300,225 V250 M900,225 V250" stroke="{INK}" stroke-width="4" fill="none"/>'
b += card(170, 250, 260, 58, fill=GREEN, stroke=GREEN) + label(300, 288, "Natural", 26, 800, "#fff")
b += card(770, 250, 260, 58, fill=DENIM, stroke=DENIM) + label(900, 288, "Man-made", 26, 800, "#fff")
b += f'<path d="M300,308 V330 M160,330 H440 M160,330 V350 M440,330 V350 M900,308 V330 M760,330 H1040 M760,330 V350 M1040,330 V350" stroke="{INK}" stroke-width="3" fill="none"/>'
leaves = [(160, GREEN, "Plant", "cellulose", g(0,0,0.42,cotton()), "cotton, linen, jute"),
          (440, GREEN, "Animal", "protein", g(0,0,0.38,sheep()), "wool, silk"),
          (760, SKY, "Regenerated", "made from wood pulp", g(0,0,0.42,tree()), "viscose, lyocell"),
          (1040, DENIM, "Synthetic", "made from oil and gas", g(0,0,0.38,barrel()), "polyester, nylon")]
for x, c, n, s, icon, ex in leaves:
    b += card(x-125, 350, 250, 240, top=c)
    b += g(x, 425, 1, icon)
    b += label(x, 505, n, 24, 800) + label(x, 532, s, 16, 500, MUTED) + label(x, 568, ex, 18, 700, c)
save(D+"02-fibre-family-tree.svg", canvas("Natural and man-made fibres", b))

# 2. How each type of fibre is obtained
b = title("Grown or made?", "How natural and man-made fibres are obtained")
rows = [(220, GREEN, "Natural", [("Grow", g(0,0,0.36,cotton())), ("Harvest", g(0,0,0.36,scissors())), ("Clean", g(0,0,0.36,drop(SKY))), ("Mostly short fibres", g(0,0,0.36,nonwoven(TAN)))]),
        (440, DENIM, "Man-made", [("Raw material", g(0,0,0.34,barrel())), ("Melt or dissolve", g(0,0,0.36,beaker(SKY))), ("Spinneret", g(0,0,0.42,spinneret())), ("Long filaments", g(0,0,0.36,cone(SKY)))])]
for y, c, name, steps in rows:
    b += card(40, y-85, 1120, 190, top=c) + label(140, y+8, name, 26, 800, c)
    for i, (n, icon) in enumerate(steps):
        x = 360 + i*230
        b += f'<circle cx="{x}" cy="{y-10}" r="52" fill="{PAPER}"/>' + g(x, y-10, 1, icon) + label(x, y+72, n, 19, 700)
        if i < 3: b += arrow(x+62, y-10, x+166, y-10, 4)
b += label(600, 590, "A spinneret works like a shower head: liquid fibre material is pushed through tiny holes.", 19, 500, MUTED)
save(D+"02-grown-or-made.svg", canvas("Grown or made", b))

# 3. Comparison table
b = title("Natural vs synthetic: general differences", "Typical behaviour; individual fibres and blends vary")
rows = [("Absorbs moisture (sweat)", "Good", "Low"), ("Wrinkles and shrinkage", "More likely", "Resists"),
        ("Breaks down in nature", "Faster", "Very slowly"), ("Cost to produce", "Usually higher", "Usually lower"),
        ("Supply", "Weather and harvest", "Factory, all year")]
b += card(110, 140, 980, 430)
b += label(340, 190, "Property", 22, 800, MUTED) + label(720, 190, "Natural", 24, 800, GREEN) + label(940, 190, "Synthetic", 24, 800, DENIM)
for i, (p, n, s) in enumerate(rows):
    y = 210 + i*70
    if i % 2 == 0: b += f'<rect x="112" y="{y}" width="976" height="70" fill="#f7f4ec"/>'
    b += label(140, y+44, p, 22, 700, INK, "start") + label(720, y+44, n, 21, 600) + label(940, y+44, s, 21, 600)
save(D+"02-natural-vs-synthetic.svg", canvas("Natural vs synthetic", b))

# 4. World fibre production 2024
b = title("Which fibres does the world make most?", "Share of global fibre production in 2024 (about 132 million tonnes)")
data = [("Polyester", 59, DENIM), ("Cotton", 19, GREEN), ("Regenerated (viscose etc.)", 6, SKY),
        ("Other plant fibres", 5, "#5e7d4a"), ("Other synthetics", 5, "#4a6fa8"), ("Wool", 0.9, GOLD)]
for i, (n, v, c) in enumerate(data):
    y = 160 + i*66; w = v*9.5
    b += label(380, y+33, n, 21, 700, INK, "end")
    b += f'<rect x="400" y="{y+6}" width="{max(w,4):.0f}" height="40" rx="6" fill="{c}"/>'
    b += label(400+max(w,4)+14, y+34, f"about {v}%" if v >= 1 else "under 1%", 21, 800, INK, "start")
b += label(600, 590, "Source: Textile Exchange, Materials Market Report 2025. Small fibre groups not shown.", 18, 500, MUTED)
save(D+"02-world-fibre-share.svg", canvas("Global fibre production 2024", b))
print("done")
