# Figures for Textile Basics lesson 7 (Spinning: how fibre becomes yarn).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-07.py
# Facts: NPTEL spinning course (combing removes 8-25% as noil; delivery speeds ring up to 30 m/min,
# rotor and air-jet up to 250 m/min); Cotton Incorporated CottonWorks (ring/rotor/air-jet, sliver vs roving,
# rotor up to 10x ring per spindle, Z twist, Ne 48/2 = Ne 24/1); Wikipedia "Doubling (textiles)" as starting point.
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"

# 1. Overview: the cotton spinning line
b = title("Spinning: how fibre becomes yarn", "The main steps in a cotton spinning mill")
steps = [("Bale", "fibre arrives", g(0, 0, 0.6, bale()), TAN),
         ("Blowroom", "open and clean", g(0, 0, 0.55, factory(SKY)), SKY),
         ("Carding", "fibre into sliver", g(-6, -6, 0.62, card_drum()), DENIM),
         ("Drawing", "even out slivers", g(0, -4, 0.6, sliver_can()), SKY),
         ("Roving", "thinner, light twist", g(0, 0, 0.6, bobbin(TAN)), GOLD),
         ("Spinning", "twist into yarn", g(0, 0, 0.6, bobbin(GOLD)), GREEN)]
for i, (n, sub, icon, c) in enumerate(steps):
    x = 115 + i*194
    b += card(x-85, 140, 170, 240, top=c)
    b += g(x, 235, 1, icon)
    b += step(x-62, 170, str(i+1), "", c, 18)
    b += label(x, 335, n, 22, 800) + label(x, 362, sub, 15, 600, MUTED)
    if i < 5: b += arrow(x+86, 260, x+107, 260, 4)
b += f'<path d="M503,385 V410 H697 V385" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="7 6"/>'
b += f'<rect x="445" y="425" width="310" height="70" rx="14" fill="#fff" stroke="{GOLD}" stroke-width="3"/><line x1="600" y1="410" x2="600" y2="425" stroke="{GOLD}" stroke-width="3"/>'
b += label(600, 455, "Combing (optional)", 21, 800, GOLD) + label(600, 482, "between carding and drawing", 16, 600, MUTED)
b += card(800, 425, 370, 70, top=GREEN) + label(985, 455, "Then: winding onto cones", 21, 800) + label(985, 482, "ready for knitting or weaving", 16, 600, MUTED)
b += f'<rect x="200" y="530" width="800" height="44" rx="22" fill="{INK}"/>' + label(600, 559, "Every step makes the strand thinner, cleaner and more even", 19, 800, "#fff")
save(D+"07-spinning-steps.svg", canvas("Spinning steps", b))

# 2. Carded vs combed (NPTEL combing: 8 to 25% noil)
b = title("Carded or combed yarn?", "Combing takes out the short fibres before spinning")
for k, (x, name, c, lens, notes) in enumerate([
        (40, "Carded", DENIM, [300, 120, 260, 90, 310, 140, 280, 70, 230], ["mix of long and short fibres", "more hairy, a bit rougher", "lower cost"]),
        (620, "Combed", GREEN, [300, 310, 280, 290, 300, 270, 305, 285, 295], ["long fibres lying parallel", "smoother, stronger, more even", "costs more"])]):
    b += card(x, 140, 540, 420, top=c)
    b += label(x+270, 190, name + " yarn", 28, 800, c)
    for i, L in enumerate(lens):
        off = (i*37) % (320-L) if L < 320 else 0
        b += g(x+110+off, 225+i*20, 1, fibre(L, c, 0, 4))
    for j, t in enumerate(notes):
        b += f'<circle cx="{x+110}" cy="{438+j*34}" r="6" fill="{c}"/>' + label(x+128, 445+j*34, t, 19, 700, INK, "start")
b += f'<rect x="230" y="580" width="740" height="44" rx="22" fill="{GOLD}"/>' + label(600, 609, "Combing removes about 8 to 25% of the fibre as short \u201cnoil\u201d", 19, 800, INK)
b += label(1150, 650, "Source: NPTEL spinning course", 14, 600, MUTED, "end")
save(D+"07-carded-vs-combed.svg", canvas("Carded vs combed", b))

# 3. Three spinning systems (CottonWorks; NPTEL speeds)
b = title("Three ways to spin cotton yarn", "Ring, rotor (open-end) and air-jet compared")
cols = [("Ring", GOLD, "roving", 30, ["finest counts, softest feel", "the quality benchmark", "slowest; needs winding"]),
        ("Rotor (open-end)", DENIM, "sliver", 250, ["best for coarse counts", "used for most denim yarn", "less soft than ring"]),
        ("Air-jet", SKY, "sliver", 250, ["very fast", "sheeting, poly-cotton blends", "weaker than ring yarn"])]
for i, (n, c, feed, sp, notes) in enumerate(cols):
    x = 40 + i*380
    b += card(x, 135, 360, 445, top=c)
    b += label(x+180, 180, n, 26, 800, c)
    b += label(x+180, 212, "fed with " + feed, 17, 600, MUTED)
    b += f'<rect x="{x+40}" y="240" width="280" height="30" rx="8" fill="#eee9dd"/><rect x="{x+40}" y="240" width="{280*sp/250:.0f}" height="30" rx="8" fill="{c}"/>'
    b += label(x+180, 300, f"up to {sp} m/min", 22, 800)
    b += label(x+180, 326, "delivery speed", 15, 600, MUTED)
    for j, t in enumerate(notes):
        b += f'<circle cx="{x+40}" cy="{388+j*46}" r="6" fill="{c}"/>' + label(x+56, 395+j*46, t, 18, 700, INK, "start")
b += label(1150, 650, "Sources: NPTEL spinning course; Cotton Incorporated", 14, 600, MUTED, "end")
save(D+"07-ring-rotor-airjet.svg", canvas("Ring, rotor and air-jet", b))

# 4. Twist and plies (CottonWorks)
b = title("Twist holds the fibres together", "S twist, Z twist, single and ply yarns")
b += card(40, 135, 540, 440, top=DENIM)
b += label(310, 180, "Direction of twist", 24, 800, DENIM)
b += g(200, 320, 1, twisted("S", SKY)) + g(420, 320, 1, twisted("Z", DENIM))
b += label(200, 440, "S twist", 24, 800) + label(420, 440, "Z twist", 24, 800)
b += label(200, 468, "slants like \\", 17, 600, MUTED) + label(420, 468, "slants like /", 17, 600, MUTED)
b += label(310, 530, "Most single yarns are Z twist", 19, 700, INK)
b += card(620, 135, 540, 440, top=GREEN)
b += label(890, 180, "Single and ply yarn", 24, 800, GREEN)
b += g(780, 320, 1, twisted("Z", GREEN))
b += g(1000, 320, 1, ply())
b += label(780, 440, "Ne 24/1", 24, 800) + label(1000, 440, "Ne 48/2", 24, 800)
b += label(780, 468, "one strand", 17, 600, MUTED) + label(1000, 468, "two strands twisted", 17, 600, MUTED)
b += label(890, 530, "Both have about the same thickness", 19, 700, INK)
b += label(1150, 650, "Source: Cotton Incorporated", 14, 600, MUTED, "end")
save(D+"07-twist-and-ply.svg", canvas("Twist and ply", b))
print("done")
