# Figures for Textile Basics lesson 3 (Cotton). Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-03.py
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"

def closed_boll_plant():
    s = f'<path d="M0,80 V-40 M0,10 L-45,-20 M0,-10 L45,-40" stroke="{BROWN}" stroke-width="8" stroke-linecap="round" fill="none"/>'
    s += "".join(f'<ellipse cx="{x}" cy="{y}" rx="20" ry="26" fill="#6b8f4e"/>' for x, y in [(-50,-34),(50,-54),(0,-62)])
    s += f'<path d="M-30,80 H30" stroke="{BROWN}" stroke-width="10" stroke-linecap="round"/>'
    return s

def basket():
    puffs = "".join(f'<circle cx="{x}" cy="{y}" r="26" fill="#fff" stroke="#e1d9c6" stroke-width="3"/>' for x, y in [(-45,-40),(0,-55),(45,-40),(-20,-30),(25,-30)])
    weave = "".join(f'<line x1="{x}" y1="-20" x2="{x*0.8:.0f}" y2="70" stroke="#8a6a44" stroke-width="3"/>' for x in range(-60, 61, 20))
    return (puffs + f'<path d="M-75,-20 H75 L60,70 H-60z" fill="#c9a77a" stroke="#8a6a44" stroke-width="4"/>{weave}'
            + "".join(f'<line x1="-70" y1="{y}" x2="70" y2="{y}" stroke="#8a6a44" stroke-width="3"/>' for y in (10, 40)))

# 1. Field to bale (overview)
b = title("Cotton: from field to bale", "The journey before cotton reaches a spinning mill")
steps = [("Grow", "long frost-free season", closed_boll_plant(), 0.9),
         ("Boll opens", "white fibre on seeds", cotton(), 0.7),
         ("Harvest", "by machine or by hand", basket(), 0.7),
         ("Gin", "lint pulled from seeds", gin(), 0.75),
         ("Bale", "lint pressed tight", bale(), 0.8),
         ("Spinning mill", "next: yarn", cone(SKY), 0.75)]
for i, (n, sub, icon, sc) in enumerate(steps):
    x = 115 + i*194
    b += card(x-85, 170, 170, 330, top=GREEN if i < 3 else DENIM)
    b += step(x, 215, str(i+1), "", GREEN if i < 3 else DENIM, 22)
    b += g(x, 335, sc, icon)
    b += label(x, 445, n, 22, 800) + label(x, 474, sub, 15, 500, MUTED)
    if i < 5: b += arrow(x+87, 335, x+106, 335, 4)
b += label(600, 560, "Farm (steps 1 to 3)  ·  Gin (steps 4 and 5)  ·  Textile industry (step 6)", 20, 600, MUTED)
save(D+"03-field-to-bale.svg", canvas("Cotton from field to bale", b))

# 2. Gin outputs
b = title("What a cotton gin produces", "Ginning separates seed cotton into two products")
b += card(60, 200, 250, 300, top=GREEN) + g(185, 320, 0.85, cotton()) + label(185, 450, "Seed cotton", 24, 800) + label(185, 478, "fibre still on the seeds", 16, 500, MUTED)
b += arrow(320, 350, 400, 350, 6)
b += card(410, 220, 240, 260, top=DENIM) + g(530, 330, 0.85, gin()) + label(530, 440, "Gin", 26, 800) + label(530, 466, "dry, clean, saws", 16, 500, MUTED)
b += f'<path d="M660,330 C720,330 720,230 775,230" stroke="{INK}" stroke-width="5" fill="none" marker-end="url(#ah)"/>'
b += f'<path d="M660,370 C720,370 720,470 775,470" stroke="{INK}" stroke-width="5" fill="none" marker-end="url(#ah)"/>'
b += card(785, 140, 375, 180, top=SKY) + g(870, 225, 0.55, bale()) + label(1050, 205, "Lint", 26, 800) + label(1050, 235, "the textile fibre", 17, 600, SKY) + label(1050, 262, "to spinning mills", 17, 500, MUTED)
b += card(785, 380, 375, 180, top=GOLD)
b += g(835, 470, 0.9, seed()) + g(890, 480, 0.9, seed())
b += label(1050, 440, "Cottonseed", 26, 800) + label(1050, 470, "crushed for cooking oil", 17, 600, BROWN) + label(1050, 497, "rest becomes animal feed", 17, 500, MUTED)
save(D+"03-gin-outputs.svg", canvas("What a cotton gin produces", b))

# 3. Top producers 2024/25 (USDA FAS, Cotton: World Markets and Trade, May 2025)
b = title("The world's biggest cotton growers", "Cotton production in the 2024/25 season, million bales (1 bale = 480 lb, about 218 kg)")
data = [("China", 32, RED), ("India", 25, GOLD), ("Brazil", 17, GREEN), ("United States", 14.4, DENIM)]
for i, (n, v, c) in enumerate(data):
    y = 165 + i*90; w = v*19
    b += label(300, y+40, n, 24, 800, INK, "end")
    b += f'<rect x="320" y="{y+8}" width="{w:.0f}" height="50" rx="8" fill="{c}"/>'
    b += label(320+w+16, y+43, f"about {v:g} million", 22, 800, INK, "start")
b += card(140, 535, 920, 50, fill="#fff") + label(600, 568, "World total: about 121 million bales. Bangladesh grows very little and imports most of its cotton.", 18, 600, MUTED)
b += label(1160, 520, "Source: USDA FAS, May 2025", 15, 500, MUTED, "end")
save(D+"03-top-producers.svg", canvas("Top cotton growers 2024/25", b))

# 4. Staple length (drawn to scale: 12 px = 1 mm)
b = title("Staple length: why longer cotton costs more", "Fibre length drawn to scale, in millimetres")
X0 = 300; MM = 12
b += card(40, 140, 1120, 450)
# ruler
b += f'<line x1="{X0}" y1="500" x2="{X0+40*MM}" y2="500" stroke="{INK}" stroke-width="3"/>'
for mm in range(0, 41, 5):
    x = X0 + mm*MM
    b += f'<line x1="{x}" y1="500" x2="{x}" y2="{488 if mm%10 else 482}" stroke="{INK}" stroke-width="2"/>' + label(x, 526, f"{mm}", 16, 600, MUTED)
b += label(X0+40*MM+20, 505, "mm", 16, 700, MUTED, "start")
rows = [(230, "Upland", "about 90% of world cotton", 22, 24, GREEN, "Everyday T-shirts, denim, towels"),
        (380, "Extra-long staple", "Pima, Egyptian: about 5%", 32, 40, DENIM, "Premium shirts, fine bedding")]
for y, n, sub, lo, hi, c, use in rows:
    b += label(270, y-8, n, 22, 800, INK, "end") + label(270, y+20, sub, 15, 500, MUTED, "end")
    b += f'<rect x="{X0+lo*MM}" y="{y-26}" width="{(hi-lo)*MM}" height="52" rx="6" fill="{c}" opacity=".15"/>'
    for k in range(3):
        b += g(X0, y-12+k*12, 1, fibre(((lo+hi)/2 + (k-1)*0.8)*MM, c, 0, 4))
    b += label(X0+hi*MM+18, y-4, f"about {lo} to {hi} mm", 20, 800, c, "start") + label(X0+hi*MM+18, y+20, use, 15, 500, MUTED, "start")
b += label(600, 568, "Longer fibres spin into finer, smoother, stronger yarn. Source: Cotton Incorporated.", 17, 500, MUTED)
save(D+"03-staple-length.svg", canvas("Cotton staple length", b))
print("done")
