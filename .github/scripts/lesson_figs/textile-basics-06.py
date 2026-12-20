# Figures for Textile Basics lesson 6 (Viscose, lyocell and other cellulosic fibres).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-06.py
# Facts: Textile Exchange Materials Market Report 2025 (2024 data); NPTEL lyocell notes (NMMO, ~99.5% recovery);
# Coats "Know About Textile Fibres" (moisture regain); Wikipedia "Rayon" as starting point (process steps, history).
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"

# 1. Overview: from tree to fibre
b = title("Viscose, lyocell and other cellulosic fibres", "Man-made fibres that start from wood")
steps = [("Trees", "wood is the main source", g(0, 0, 0.62, tree()), GREEN),
         ("Pulp", "purified cellulose sheets", g(0, 5, 0.75, pulp()), TAN),
         ("Dissolve", "cellulose made liquid", g(0, 0, 0.62, beaker(SKY)), SKY),
         ("Spin", "pushed into a bath", g(0, 10, 0.62, bath()), DENIM),
         ("Fibre", "staple or filament", g(0, 0, 0.62, cone(GREEN)), GREEN)]
for i, (n, sub, icon, c) in enumerate(steps):
    x = 140 + i*230
    b += card(x-95, 140, 190, 250, top=c)
    b += g(x, 245, 1, icon)
    b += label(x, 345, n, 24, 800) + label(x, 372, sub, 15, 600, MUTED)
    if i < 4: b += arrow(x+97, 260, x+132, 260, 4)
names = [("Viscose", "the most common", DENIM), ("Modal", "stronger when wet", SKY),
         ("Lyocell", "solvent is reused", GREEN), ("Cupro", "very fine, silk-like", GOLD)]
for i, (n, sub, c) in enumerate(names):
    x = 45 + i*280
    b += f'<rect x="{x}" y="420" width="260" height="84" rx="14" fill="#fff" stroke="{c}" stroke-width="3"/>'
    b += label(x+130, 455, n, 24, 800, c) + label(x+130, 485, sub, 16, 600, MUTED)
b += f'<rect x="250" y="530" width="700" height="44" rx="22" fill="{INK}"/>' + label(600, 559, "Together about 6% of all fibre made in the world in 2024", 19, 800, "#fff")
b += label(1150, 650, "Source: Textile Exchange", 14, 600, MUTED, "end")
save(D+"06-cellulosic-fibres.svg", canvas("Cellulosic fibres", b))

# 2. Viscose vs lyocell process (Wikipedia Rayon / NPTEL lyocell)
b = title("Two ways to turn wood pulp into fibre", "The viscose process and the lyocell process")
rows = [(150, DENIM, "Viscose", ["Pulp soaked in", "caustic soda"], ["Carbon disulfide", "added"], ["Liquid ripens", "(viscose solution)"], ["Spun into an", "acid bath"],
         "Many chemical steps. Carbon disulfide is toxic, so it must be captured."),
        (385, GREEN, "Lyocell", ["Pulp mixed with", "NMMO + water"], ["Dissolves directly,", "no chemical change"], ["Spun through an", "air gap"], ["Into a water", "bath, then washed"],
         "Fewer steps. About 99.5% of the solvent is recovered and reused.")]
for y, c, name, *boxes, note in rows:
    b += card(40, y, 1120, 210, top=c)
    b += label(120, y+95, name, 28, 800, c) + label(120, y+125, "process", 18, 600, MUTED)
    for k, lines in enumerate(boxes):
        x = 230 + k*230
        b += f'<rect x="{x}" y="{y+40}" width="200" height="96" rx="12" fill="{c}" opacity=".12"/>' + step(x+24, y+40, str(k+1), "", c, 20)
        b += label(x+100, y+82, lines[0], 18, 700) + label(x+100, y+108, lines[1], 18, 700)
        if k < 3: b += arrow(x+202, y+88, x+226, y+88, 4)
    b += label(600, y+180, note, 18, 700, c)
b += label(1150, 650, "Sources: NPTEL lyocell notes; viscose process steps", 14, 600, MUTED, "end")
save(D+"06-viscose-vs-lyocell.svg", canvas("Viscose vs lyocell process", b))

# 3. Cellulosic fibre production 2024 (Textile Exchange Materials Market Report 2025)
b = title("How much cellulosic fibre is made?", "Man-made cellulosic fibres in 2024: about 8.4 million tonnes")
bars = [("Viscose", 6.7, DENIM), ("Lyocell", 0.4, GREEN), ("All other cellulosics", 1.3, GREY)]
for i, (n, v, c) in enumerate(bars):
    y = 165 + i*90
    b += label(330, y+38, n, 22, 800, INK, "end")
    b += f'<rect x="350" y="{y+8}" width="{v*100:.0f}" height="48" rx="8" fill="{c}"/>'
    b += label(362 + v*100, y+41, f"{v} million t", 22, 800, INK, "start")
b += label(350, 445, "Other cellulosics = the rest of the 8.4 million tonnes (worked out from the report totals)", 15, 600, MUTED, "start")
b += card(60, 475, 520, 110, top=GOLD)
b += label(320, 520, "About 6% of world fibre", 22, 800) + label(320, 552, "(polyester is about 59%)", 18, 600, MUTED)
b += card(620, 475, 520, 110, top=SKY)
b += label(880, 520, "Recycled: only about 1%", 22, 800) + label(880, 552, "of cellulosic fibre in 2024", 18, 600, MUTED)
b += label(1150, 650, "Source: Textile Exchange Materials Market Report 2025", 14, 600, MUTED, "end")
save(D+"06-cellulosic-production.svg", canvas("Cellulosic fibre production 2024", b))

# 4. Comparison table (Coats; Wikipedia Rayon; NPTEL)
b = title("Cellulosic fibres at a glance", "A quick guide for merchandisers")
b += card(40, 135, 1120, 455)
b += f'<rect x="40" y="135" width="1120" height="54" rx="14" fill="{INK}"/>'
for x, h in ((140, "Fibre"), (430, "How it is made"), (740, "Strong points"), (1010, "Watch out")):
    b += label(x, 170, h, 20, 800, "#fff")
rows = [("Viscose", DENIM, "pulp + caustic soda + CS\u2082", "soft, drapes, takes up moisture", "weak when wet"),
        ("Modal", SKY, "stretched viscose, often beech", "stronger when wet, pills less", "name began as a brand"),
        ("Lyocell", GREEN, "pulp dissolved in NMMO", "no CS\u2082, solvent is reused", "costs more than viscose"),
        ("Cupro", GOLD, "cellulose + copper solution", "fine and silky feel", "mostly made in Japan"),
        ("Acetate", RED, "chemically changed cellulose", "shiny, drapes well (satins)", "loses strength when wet")]
for r, (n, c, how, good, bad) in enumerate(rows):
    y = 190 + r*80
    if r % 2: b += f'<rect x="42" y="{y}" width="1116" height="80" fill="#f7f4ec"/>'
    b += label(140, y+48, n, 21, 800, c)
    b += label(430, y+48, how, 17, 600)
    b += label(740, y+48, good, 17, 600, GREEN)
    b += label(1010, y+48, bad, 17, 600, RED)
save(D+"06-cellulosic-compared.svg", canvas("Cellulosic fibres compared", b))
print("done")
