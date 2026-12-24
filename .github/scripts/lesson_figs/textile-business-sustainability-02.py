# Figures for Textile and Business Sustainability lesson 2 (Choosing better materials).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-business-sustainability-02.py
# Facts: Textile Exchange Materials Market Report 2026 (2025 data); MIT Technology Review Dec 2025
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-business-sustainability/"
def out(name, caption, body, source=""):
    save(D+name+".svg", canvas(caption, body + (label(1150, 650, "Source: "+source, 14, 600, MUTED, "end") if source else "")))

b = title("Four lower-impact material choices", "Each one helps, and each one has a limit")
b += icon_cards([("Organic cotton", "Grown without synthetic pesticides. Check the certificate.", cotton(), GREEN),
                 ("Recycled cotton", "Uses cutting waste and old clothes. Fibres get shorter.", recycle(DENIM), DENIM),
                 ("Recycled polyester", "Less new oil. Most still comes from bottles.", chips(), SKY),
                 ("Lyocell", "Made from wood. The solvent is used again and again.", tree(), GOLD)], y=145, h=400, size=20, head=25)
out("02-better-materials", "Lower-impact materials", b)

b = title("What the world's fibre was made of in 2025", "About 139 million tonnes in total")
b += bars([("Polyester", "82.5 million tonnes", 59, "59%", SKY), ("Cotton", "25.7 million tonnes", 18, "18%", GREEN),
           ("Man-made cellulosic", "viscose, lyocell and others", 7, "7%", GOLD), ("Polyamide", "also called nylon", 5, "5%", DENIM),
           ("Everything else", "wool, linen, jute, others", 11, "about 11%", GREY)], y=150, rh=86)
out("02-fibre-share-2025", "World fibre share 2025", b, "Textile Exchange, 2026 report")

b = title("How much fibre is recycled?", "Share of all fibre made in the world in 2025")
b += "".join(f'<rect x="{60+(k%20)*26}" y="{150+(k//20)*62}" width="20" height="50" rx="4" fill="{GREEN if k < 7 else (SKY if k == 7 else "#dcd6c6")}"/>' for k in range(100))
b += label(320, 500, "Each bar is 1% of world fibre", 19, 600, MUTED)
b += card(640, 145, 520, 125, top=GREEN) + label(665, 200, "7.6% is recycled", 30, 800, GREEN, "start") + label(665, 238, "The same share as in 2024", 19, 600, MUTED, "start")
b += card(640, 290, 520, 125, top=DENIM) + label(665, 345, "Mostly plastic bottles", 30, 800, DENIM, "start") + label(665, 383, "About 97% of recycled polyester starts as bottles", 18, 600, MUTED, "start")
b += card(640, 435, 520, 125, top=RED) + label(665, 490, "Under 1% from old textiles", 30, 800, RED, "start") + label(665, 528, "Clothes back into clothes is still very rare", 19, 600, MUTED, "start")
out("02-recycled-fibre", "Recycled fibre", b.replace(f'fill="{SKY}"/>', f'fill="{GREEN}" opacity=".6"/>'), "Textile Exchange, 2026 report")
