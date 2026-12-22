# Figures for Textile Basics lesson 8 (Yarn count and yarn types explained).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-08.py
# Facts: Cotton Incorporated CottonWorks and NPTEL (Ne = 840-yard hanks per pound, Nm = km per kg, tex = g per 1,000 m,
# denier = g per 9,000 m; tex = 590.6/Ne, denier = 5315/Ne, Nm = Ne x 1.69); Heddels (denim Ne 4 to 12.5,
# chambray and lighter Ne 12.5 to 30); Online Clothing Study (T-shirt single jersey 20 to 40 count);
# NIOS and Textile Learner (yarn types); Wikipedia "Heather (fabric)" (melange).
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"

# 1. Overview: count vs thickness, with typical uses on the same scale
b = title("Cotton count: a higher number means a finer yarn", "Yarn thickness and typical uses on the cotton count (Ne) scale")
X = lambda ne: 190 + ne*22.5
b += card(40, 135, 1120, 450, top=DENIM)
for ne in (10, 20, 30, 40):
    b += g(X(ne), 235, 1, strand(44/math.sqrt(ne/10), DENIM, 150))   # width follows 1/sqrt(count)
    b += f'<line x1="{X(ne)}" y1="318" x2="{X(ne)}" y2="350" stroke="{MUTED}" stroke-width="3"/>'
    b += label(X(ne), 382, f"Ne {ne}", 24, 800)
b += f'<line x1="{X(0)}" y1="334" x2="{X(40)+40}" y2="334" stroke="{INK}" stroke-width="4" marker-end="url(#ah)"/>'
b += label(X(0)+10, 240, "thicker", 20, 700, MUTED)
b += label(X(40)-60, 240, "finer", 20, 700, MUTED)
for y, lo, hi, c, name in [(405, 4, 12.5, DENIM, "Denim"), (460, 12.5, 30, SKY, "Chambray and lighter"), (515, 20, 40, GREEN, "T-shirt single jersey")]:
    b += f'<rect x="{X(lo)}" y="{y}" width="{(hi-lo)*22.5}" height="42" rx="10" fill="{c}"/>'
    b += label((X(lo)+X(hi))/2, y+28, f"{name} {lo:g} to {hi:g}", 18, 800, "#fff")
b += label(1160, 650, "Sources: Heddels; Online Clothing Study. Typical ranges only.", 14, 600, MUTED, "end")
save(D+"08-count-overview.svg", canvas("Yarn count and thickness", b))

# 2. Indirect vs direct systems
b = title("Two ways to number a yarn", "Fix the weight and measure length, or fix the length and measure weight")
for x, name, c, icon, rule, rows in [
        (40, "Indirect: length per weight", DENIM, cone(DENIM), "Higher number = finer yarn",
         [("Ne", "840-yard hanks in 1 pound"), ("Nm", "kilometres in 1 kilogram")]),
        (620, "Direct: weight per length", GREEN, cone(GREEN), "Higher number = thicker yarn",
         [("tex", "grams in 1,000 metres"), ("denier", "grams in 9,000 metres")])]:
    b += card(x, 135, 540, 445, top=c) + label(x+270, 185, name, 27, 800, c)
    b += g(x+130, 275, .72, icon)
    thin, thick = strand(10, c, 110), strand(34, c, 110)
    a, z = (thick, thin) if c == DENIM else (thin, thick)
    b += g(x+270, 270, 1, a) + arrow(x+305, 270, x+375, 270) + g(x+415, 270, 1, z)
    b += label(x+270, 352, "low", 17, 700, MUTED) + label(x+415, 352, "high", 17, 700, MUTED)
    for j, (u, t) in enumerate(rows):
        y = 375 + j*62
        b += f'<rect x="{x+30}" y="{y}" width="480" height="50" rx="10" fill="{PAPER}"/>'
        b += label(x+50, y+33, u, 23, 800, c, "start") + label(x+150, y+33, t, 20, 600, INK, "start")
    b += f'<rect x="{x+30}" y="510" width="480" height="48" rx="24" fill="{c}"/>' + label(x+270, 541, rule, 21, 800, "#fff")
b += label(1160, 650, "Sources: Cotton Incorporated; NPTEL", 14, 600, MUTED, "end")
save(D+"08-direct-indirect.svg", canvas("Direct and indirect systems", b))

# 3. Conversion table
b = title("The same yarn in four systems", "Read across each row: every number describes one yarn (rounded)")
cx = [205, 420, 620, 820, 1020]
b += card(60, 135, 1080, 345)
b += f'<rect x="60" y="135" width="1080" height="68" rx="14" fill="{INK}"/>'
for x, t in zip(cx, ["Thickness", "Ne", "Nm", "tex", "denier"]): b += label(x, 178, t, 24, 800, "#fff")
for i, ne in enumerate((10, 20, 30, 40)):
    y = 203 + i*69
    if i % 2: b += f'<rect x="62" y="{y}" width="1076" height="69" fill="{PAPER}"/>'
    w = 40/math.sqrt(ne/10)
    b += f'<g transform="translate({cx[0]},{y+35}) rotate(90) scale(-1,1)">{strand(w, DENIM, 170)}</g>'
    for x, t, c in zip(cx[1:], [f"{ne}", f"{ne*1.6934:.0f}", f"{590.6/ne:.1f}", f"{5315/ne:.0f}"], [DENIM, DENIM, GREEN, GREEN]):
        b += label(x, y+44, t, 26, 800, c)
b += label(520, 512, "goes up as yarn gets finer", 19, 700, DENIM) + label(920, 512, "goes down as yarn gets finer", 19, 700, GREEN)
b += f'<rect x="60" y="535" width="1080" height="54" rx="27" fill="{GOLD}"/>' + label(260, 570, "tex = 590.6 ÷ Ne", 22, 800) + label(600, 570, "denier = 5315 ÷ Ne", 22, 800) + label(940, 570, "Nm = Ne × 1.69", 22, 800)
b += label(1160, 650, "Conversion factors: Cotton Incorporated", 14, 600, MUTED, "end")
save(D+"08-conversion-table.svg", canvas("Yarn count conversion", b))

# 4. Yarn types
b = title("Six yarn types to know", "How each one looks up close (simplified)")
types = [("spun", "Spun", DENIM, "short fibres twisted together", "e.g. cotton yarn"),
         ("filament", "Filament", SKY, "long continuous filaments", "smooth, e.g. polyester"),
         ("textured", "Textured", GREEN, "crimped or coiled filament", "bulkier, with more stretch"),
         ("core", "Core-spun", DENIM, "a core wrapped in fibre", "e.g. stretchy elastane core"),
         ("slub", "Slub", BROWN, "thick and thin places", "uneven, natural look"),
         ("melange", "Melange", MUTED, "fibres dyed before spinning", "e.g. grey heather")]
for i, (k, n, c, d1, d2) in enumerate(types):
    x = 40 + (i % 3)*380; y = 132 + (i//3)*236
    b += card(x, y, 360, 220, top=c) + label(x+180, y+48, n, 25, 800, c)
    b += g(x+180, y+100, 1, yarn_type(k, c))
    b += label(x+180, y+165, d1, 19, 700) + label(x+180, y+193, d2, 17, 600, MUTED)
b += label(1160, 650, "Sources: NIOS; Textile Learner; Wikipedia", 14, 600, MUTED, "end")
save(D+"08-yarn-types.svg", canvas("Yarn types", b))
print("done")
