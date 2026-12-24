# Figures for Textile and Business Sustainability lesson 7 (Circular fashion).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-business-sustainability-07.py
# Facts: EEA, The role of design in Europe's circular economy; Ellen MacArthur Foundation Jeans Redesign Guidelines
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-business-sustainability/"
def out(name, caption, body, source=""):
    save(D+name+".svg", canvas(caption, body + (label(1150, 650, "Source: "+source, 14, 600, MUTED, "end") if source else "")))

b = title("From a straight line to a circle", "The big idea behind circular fashion")
b += card(40, 130, 1120, 170, top=RED) + label(130, 225, "Straight line", 24, 800, RED)
for k, (t, icon) in enumerate([("Take", barrel()), ("Make", factory()), ("Wear", tshirt()), ("Throw away", box())]):
    x = 320+k*225; b += g(x, 205, .55, icon) + label(x, 285, t, 21, 800)
    if k < 3: b += arrow(x+75, 210, x+150, 210, 4)
b += card(40, 318, 1120, 262, top=GREEN) + label(130, 445, "Circle", 28, 800, GREEN) + label(130, 475, "Keep it in use", 17, 600, MUTED)
for k, (t, icon) in enumerate([("Design well", scissors()), ("Wear longer", tshirt(GREEN)), ("Repair, resell", needle()), ("Recycle", recycle())]):
    x = 320+k*225; b += g(x, 395, .55, icon) + label(x, 482, t, 21, 800)
    if k < 3: b += arrow(x+75, 398, x+150, 398, 4)
b += f'<path d="M995,500 V548 H320 V508" fill="none" stroke="{GREEN}" stroke-width="5" marker-end="url(#ah)"/>' + label(657, 538, "old fibre becomes new fibre", 19, 700, GREEN)
out("07-line-vs-circle", "Linear and circular fashion", b)

b = title("Design choices that decide a garment's future", "The designer and the merchandiser choose these early")
b += table(["Choice", "Harder to keep in use", "Easier to keep in use"], [
    ["Fibre", "Many fibres mixed together", "One main fibre, such as all cotton"],
    ["Stretch", "Elastane added out of habit", "Only where the fit really needs it"],
    ["Trims", "Fixed metal badges and rivets", "Few trims, easy to remove"],
    ["Colour", "Fades after a few washes", "Tested for colourfastness"],
    ["Seams", "Weak seams, no spare parts", "Strong seams, spare button, repair tips"],
    ["Label", "Fibre content missing or unclear", "Clear fibre content that stays on"]], [160, 480, 480], y=130, rh=66, size=20, col=GREEN)
out("07-design-choices", "Design for circularity", b)

b = title("Best first: what to do with a garment", "Try the top step before you move down")
for k, (t, sub, c) in enumerate([("Make less waste", "Order closer to real demand", GREEN), ("Wear longer", "Good quality and gentle washing", "#5e9a4a"), ("Reuse", "Resell, donate, rent, swap", SKY),
                                 ("Repair and remake", "Mend it or turn it into something new", DENIM), ("Recycle", "Turn old fibre into new material", GOLD), ("Burn or landfill", "The last choice", RED)]):
    w = 1060-k*110; y = 132+k*75
    b += f'<rect x="{600-w/2}" y="{y}" width="{w}" height="66" rx="10" fill="{c}"/>' + label(600, y+30, t, 23, 800, "#fff" if c != GOLD else INK) + label(600, y+54, sub, 17, 600, "#fff" if c != GOLD else INK)
out("07-best-first", "Order of best choices", b)
