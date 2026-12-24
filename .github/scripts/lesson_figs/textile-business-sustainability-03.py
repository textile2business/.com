# Figures for Textile and Business Sustainability lesson 3 (Water and chemicals).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-business-sustainability-03.py
# Facts: ZDHC knowledge base (MRSL/RSL); Khan et al., Improving Effluent Treatment and Management (ETP units); PaCT figures via MIT Technology Review
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-business-sustainability/"
def out(name, caption, body, source=""):
    save(D+name+".svg", canvas(caption, body + (label(1150, 650, "Source: "+source, 14, 600, MUTED, "end") if source else "")))

b = title("What goes in and out of a dye house", "Wet processing uses the most water and chemicals")
for k, (t, icon, c) in enumerate([("Clean water", drop(), SKY), ("Dyes, chemicals", beaker(), RED), ("Steam, power", bulb(), GOLD)]):
    y = 140+k*142; b += card(50, y, 270, 126, top=c) + g(110, y+68, .5, icon) + wrap_label(165, y+66, t, 140, 21, 800, INK, "start") + arrow(328, y+63, 405, 330 + (k-1)*50, 4)
b += card(420, 150, 360, 400, top=DENIM) + g(600, 275, 1.15, factory()) + label(600, 405, "Dye house", 32, 800, DENIM) + label(600, 445, "Scour, bleach, dye,", 20, 600, MUTED) + label(600, 473, "print, wash, finish", 20, 600, MUTED)
for k, (t, icon, c) in enumerate([("Finished fabric", roll(GREEN), GREEN), ("Wastewater", drop(BROWN), BROWN), ("Smoke, sludge", barrel(), INK)]):
    y = 140+k*142; b += arrow(790, 330 + (k-1)*50, 868, y+63, 4) + card(880, y, 270, 126, top=c) + g(945, y+68, .45, icon) + wrap_label(1005, y+66, t, 135, 21, 800, INK, "start")
out("03-dye-house-in-out", "Dye house inputs and outputs", b)

b = title("Cleaning the water: inside an ETP", "ETP means effluent treatment plant")
b += icon_cards([("1. Screen", "Catch lint and threads", woven(GREY, "#e8edf5", 5), GREY),
                 ("2. Balance", "Mix the flows and correct the pH", bath(BROWN), BROWN),
                 ("3. Settle", "Chemicals clump the dirt so it sinks", beaker(GOLD), GOLD),
                 ("4. Biology", "Bacteria and air eat the pollution", bath(GREEN), GREEN),
                 ("5. Test", "Check the water before it leaves", magnifier(), SKY)], y=145, h=340, arrows=True, size=18, head=22)
b += f'<rect x="150" y="512" width="900" height="50" rx="25" fill="{INK}"/>' + label(600, 545, "The sludge left behind is waste too, and needs safe disposal", 21, 800, "#fff")
out("03-etp-stages", "Effluent treatment plant", b)

b = title("MRSL and RSL: two lists, two questions", "Buyers often ask a factory to meet both")
for x, c, n, full, q, a, e, icon in [(40, DENIM, "MRSL", "Manufacturing Restricted Substances List", "What goes into the process?", "Limits the chemicals a factory may use on purpose", "Protects workers, rivers and the product", barrel()),
                                     (615, GREEN, "RSL", "Restricted Substances List", "What is left in the product?", "Limits chemicals found in the finished garment", "Protects the person who wears it", tshirt(GREEN))]:
    b += card(x, 135, 545, 430, top=c) + g(x+105, 240, .75, icon) + label(x+200, 235, n, 46, 800, c, "start") + wrap_label(x+200, 270, full, 330, 19, 600, MUTED, "start")
    b += f'<rect x="{x+30}" y="345" width="485" height="56" rx="12" fill="{c}"/>' + label(x+272, 381, q, 24, 800, "#fff")
    b += wrap_label(x+272, 445, a, 480, 20, 700) + label(x+272, 525, e, 20, 600, MUTED)
out("03-mrsl-vs-rsl", "MRSL and RSL", b, "ZDHC")
