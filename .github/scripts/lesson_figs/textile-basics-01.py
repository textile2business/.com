# Figures for Textile Basics lesson 1. Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-01.py
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"

# 1. Fibre -> yarn -> fabric -> garment
b = title("From fibre to garment", "Every textile product follows the same basic order")
xs = [165, 455, 745, 1035]
names = [("Fibre", "e.g. cotton"), ("Yarn", "fibres twisted together"), ("Fabric", "woven or knitted"), ("Garment", "cut and sewn")]
for i, x in enumerate(xs):
    b += card(x-120, 160, 240, 380, top=[DENIM, SKY, GREEN, GOLD][i])
    b += step(x, 205, str(i+1), "", [DENIM, SKY, GREEN, GOLD][i])
    b += g(x, 350, 0.95, [cotton(), cone(SKY), woven(), tshirt(DENIM)][i])
    b += label(x, 480, names[i][0], 30, 800) + label(x, 512, names[i][1], 19, 500, MUTED)
for i in range(3): b += arrow(xs[i]+124, 350, xs[i+1]-128, 350)
save(D+"01-fibre-to-garment.svg", canvas("Fibre to garment", b))

# 2. Three ways to make fabric
b = title("Three ways to make fabric", "The same fibre can become very different fabrics")
for x, icon, name, sub in [(220, woven(), "Woven", "two yarn sets cross at right angles"),
                           (600, knit(), "Knitted", "one yarn forms rows of loops"),
                           (980, nonwoven(), "Non-woven", "fibres bonded without yarn")]:
    b += card(x-170, 150, 340, 420)
    b += g(x, 320, 1.25, icon)
    b += label(x, 485, name, 30, 800) + label(x, 520, sub, 18, 500, MUTED)
save(D+"01-woven-knit-nonwoven.svg", canvas("Woven, knitted and non-woven", b))

# 3. Fibre to finished fabric: five steps
b = title("From fibre to finished fabric", "Five main steps before fabric is ready to cut and sew")
steps = [("Fibre", "grow or make", g(0,0,0.6,cotton())), ("Spinning", "fibre to yarn", g(0,0,0.6,cone(SKY))),
         ("Fabric making", "weave or knit", g(0,0,0.6,woven(GREY, "#cfd3da"))), ("Wet processing", "dye or print", g(0,0,0.65,drop(SKY))),
         ("Finishing", "feel and performance", g(0,0,0.6,roll(GREEN)))]
for i, (n, s, icon) in enumerate(steps):
    x = 140 + i*230
    b += card(x-100, 170, 200, 330, top=DENIM)
    b += step(x, 215, str(i+1), "")
    b += g(x, 330, 1, icon)
    b += label(x, 445, n, 22, 800) + label(x, 475, s, 17, 500, MUTED)
    if i < 4: b += arrow(x+104, 330, x+124, 330, 4)
b += label(600, 560, "Fabric straight from the loom or knitting machine is called grey (greige) fabric.", 19, 500, MUTED)
save(D+"01-five-steps.svg", canvas("Fibre to finished fabric", b))

# 4. One T-shirt, several countries
b = title("One T-shirt, many stops", "A simple example of how a garment can travel")
stops = [("Cotton farm", "country A", g(0,0,0.55,cotton())), ("Spinning mill", "country B", g(0,0,0.55,cone(SKY))),
         ("Knit and dye", "Bangladesh", g(0,0,0.55,knit())), ("Sewing", "Dhaka or Chattogram", g(0,0,0.55,tshirt(DENIM))),
         ("Shipping", "by sea", g(0,0,0.5,ship())), ("UK warehouse", "then the shop", g(0,0,0.55,box()))]
for i, (n, s, icon) in enumerate(stops):
    x = 115 + i*194; y = 300 if i % 2 == 0 else 400
    b += f'<circle cx="{x}" cy="{y}" r="78" fill="#fff" stroke="#e4e0d6" stroke-width="2"/>' + g(x, y, 1, icon)
    b += label(x, y+112, n, 21, 800) + label(x, y+138, s, 16, 500, MUTED)
    if i < 5:
        nx = 115 + (i+1)*194; ny = 400 if i % 2 == 0 else 300
        b += f'<path d="M{x+60},{y+(40 if y<350 else -40)} L{nx-62},{ny+(-40 if ny>350 else 40)}" stroke="{RED}" stroke-width="4" stroke-dasharray="10 8" marker-end="url(#ah)" fill="none"/>'
save(D+"01-garment-journey.svg", canvas("A garment's journey", b))
print("done")
