# Pictures for Textile Basics lesson 13 (fabric weight, GSM, and how to measure it).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-13.py
# Facts: ISO 3801 method 5 / EN 12127 (five 100 cm2 specimens, conditioned, mean of five); ISO 139 (20 C, 65% RH);
# Printful T-shirt weight guide (120-150, 150-180, 180-254 g/m2); Makers Row GSM guide citing Thygesen (hoodies 280-400+);
# Denimhunters (midweight denim 12-16 oz; 1 oz/yd2 = 33.91 g/m2); Cotton Incorporated ISP-1009 Table I (149 to 166 g/m2).
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"
src = lambda t: label(1160, 650, t, 14, 600, MUTED, "end")

# 1. Overview: what GSM means
b = title("What does GSM mean?", "GSM = grams per square metre: the weight of one square metre of fabric")
b += card(40, 132, 545, 460, top=DENIM)
b += f'<rect x="180" y="205" width="265" height="265" fill="{SKY}"/>' + "".join(f'<path d="M{180+i*26.5:.1f},205 V470 M180,{205+i*26.5:.1f} H445" stroke="rgba(255,255,255,.45)" stroke-width="2"/>' for i in range(1, 10))
b += f'<rect x="180" y="205" width="265" height="265" fill="none" stroke="{DENIM}" stroke-width="5"/>'
b += f'<rect x="233" y="307" width="159" height="62" rx="8" fill="#fff"/>' + label(312, 350, "180 g", 36, 800, DENIM)
b += f'<path d="M180,192 H445 M180,184 v16 M445,184 v16 M167,205 V470 M159,205 h16 M159,470 h16" stroke="{INK}" stroke-width="3" fill="none"/>'
b += label(312, 180, "1 metre", 21, 800) + label(106, 345, "1 metre", 21, 800)
b += label(312, 522, "This whole square weighs 180 grams,", 22, 700) + label(312, 552, "so the fabric is 180 GSM", 22, 700)
b += card(615, 132, 545, 460, top=RED) + label(887, 184, "Measure it with a small sample", 26, 800, RED)
b += f'<circle cx="725" cy="290" r="62" fill="{SKY}" stroke="{DENIM}" stroke-width="4"/>' + label(725, 298, "100 cm²", 23, 800, "#fff") + label(725, 392, "Cut a circle", 20, 700, MUTED)
b += arrow(805, 290, 858, 290, 4)
b += f'<ellipse cx="990" cy="243" rx="62" ry="9" fill="{SKY}" stroke="{DENIM}" stroke-width="3"/>' + g(990, 252, 1, balance("1.80 g")) + label(990, 392, "Weigh it in grams", 20, 700, MUTED)
b += f'<rect x="655" y="425" width="465" height="70" rx="12" fill="{DENIM}"/>' + label(887, 471, "1.80 g × 100 = 180 GSM", 32, 800, "#fff")
b += label(887, 536, "100 pieces this size have the area of", 21, 700) + label(887, 564, "one square metre", 21, 700)
b += src("Example figures")
save(D+"13-what-is-gsm.svg", canvas("What GSM means", b))

# 2. Steps
b = title("How to measure GSM", "The small-sample method used in labs and fabric stores")
fab = f'<rect x="-108" y="-85" width="216" height="170" fill="#cfe3f3" stroke="{DENIM}" stroke-width="3"/>' + "".join(f'<rect x="{x}" y="-85" width="12" height="170" fill="{GOLD}"/>' for x in (-108, 96)) \
    + "".join(f'<circle cx="{x}" cy="{y}" r="19" fill="#fff" stroke="{RED}" stroke-width="4" stroke-dasharray="7 5"/>' + label(x, y+7, i+1, 19, 800, RED) for i, (x, y) in enumerate([(-68,-54),(-34,46),(0,-14),(34,54),(68,-46)]))
rest = f'<path d="M-90,60 H90" stroke="{BROWN}" stroke-width="10" stroke-linecap="round"/><rect x="-78" y="22" width="156" height="32" rx="6" fill="{SKY}"/>' + label(0, -38, "20°C", 38, 800, DENIM) + label(0, 0, "65% humidity", 23, 800, DENIM)
sums = "".join(label(-34, -62+i*28, f"{i+1}.", 20, 700, MUTED, "end") + label(-20, -62+i*28, v, 21, 700, INK, "start") for i, v in enumerate(["1.78 g", "1.81 g", "1.80 g", "1.82 g", "1.79 g"])) + f'<path d="M-70,62 H70" stroke="{INK}" stroke-width="3"/>' + label(0, 90, "Average 1.80 g", 22, 800, GREEN)
weigh = f'<ellipse cx="0" cy="-49" rx="62" ry="9" fill="{SKY}" stroke="{DENIM}" stroke-width="3"/>' + g(0, -40, 1, balance("1.78 g"))
for k, (n, pic, t, c) in enumerate([
    ("Rest", rest, "Lay the fabric flat with no tension and let it settle in standard air.", DENIM),
    ("Cut five", fab, "Cut five 100 cm² pieces from different places. Stay away from the edges.", RED),
    ("Weigh", weigh, "Weigh each piece on an accurate balance, in grams.", BROWN),
    ("Calculate", sums, "Take the average and multiply by 100. Here: 180 GSM.", GREEN)]):
    x = 40 + k*285; cx = x + 132
    b += card(x, 132, 265, 460, top=c) + step(x+42, 184, k+1, "", c, 22) + label(x+76, 193, n, 27, 800, c, "start")
    b += g(cx, 325, 1, pic) + wrap_label(cx, 470, t, 235, 20, 600)
b += src("Sources: ISO 3801, ISO 139. Weights are an example")
save(D+"13-measure-gsm.svg", canvas("Measuring GSM in four steps", b))

# 3. Ranges
b = title("How heavy are everyday fabrics?", "Typical ranges in GSM. There is no single official standard, so treat these as a guide")
b += card(40, 132, 1120, 470)
b += range_bars([
    ("Light T-shirt", "", 120, 150, "120 to 150", SKY),
    ("Medium T-shirt", "", 150, 180, "150 to 180", DENIM),
    ("Heavy T-shirt", "", 180, 254, "180 to 254", GREEN),
    ("Hoodie", "sweatshirt fabric", 280, 400, "280 to 400 or more", RED),
    ("Medium denim", "12 to 16 oz per sq yard", 407, 543, "about 407 to 543", BROWN)], y=160, rh=78, x0=300, full=760, hi=700)
b += src("Sources: Printful; Makers Row; Denimhunters")
save(D+"13-gsm-ranges.svg", canvas("Typical fabric weights in GSM", b))

# 4. Washing
b = title("Why GSM can change after washing", "The same finished cotton single jersey, before and after it fully shrank in a test")
S = 250; w2, h2 = S*(1-.035), S*(1-.073)
def cloth(cx, y, w, h, n, m, c): return f'<rect x="{cx-w/2:.1f}" y="{y}" width="{w:.1f}" height="{h:.1f}" fill="{c}"/>' + "".join(f'<line x1="{cx-w/2+w*i/n:.1f}" y1="{y}" x2="{cx-w/2+w*i/n:.1f}" y2="{y+h:.1f}" stroke="rgba(255,255,255,.4)" stroke-width="2"/>' for i in range(1, n)) + "".join(f'<line x1="{cx-w/2:.1f}" y1="{y+h*i/m:.1f}" x2="{cx+w/2:.1f}" y2="{y+h*i/m:.1f}" stroke="rgba(255,255,255,.4)" stroke-width="2"/>' for i in range(1, m))
b += card(40, 132, 430, 460, top=SKY) + label(255, 180, "Before", 28, 800, DENIM) + cloth(255, 205, S, S, 12, 12, SKY) + label(255, 512, "149 GSM", 40, 800, DENIM) + label(255, 556, "as delivered", 21, 600, MUTED)
b += arrow(490, 330, 700, 330, 4) + label(594, 262, "Shrinks", 24, 800) + label(594, 294, "until stable", 21, 700, MUTED) + label(594, 376, "Length −7.3%", 22, 800, RED) + label(594, 408, "Width −3.5%", 22, 800, RED)
b += card(730, 132, 430, 460, top=DENIM) + label(945, 180, "After", 28, 800, DENIM) + cloth(945, 205, w2, h2, 12, 12, DENIM)
b += f'<rect x="{945-S/2}" y="205" width="{S}" height="{S}" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="9 7"/>'
b += label(945, 512, "166 GSM", 40, 800, DENIM) + label(945, 556, "same yarn, smaller area", 21, 600, MUTED)
b += src("Source: Cotton Incorporated, ISP 1009, Table I")
save(D+"13-gsm-after-washing.svg", canvas("Shrinkage makes GSM go up", b))
print("done")
