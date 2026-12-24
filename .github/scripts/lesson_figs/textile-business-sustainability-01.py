# Figures for Textile and Business Sustainability lesson 1 (What sustainability means).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-business-sustainability-01.py
# Facts: Brundtland Report 1987 (via KTH); Apparel Impact Institute tier names
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-business-sustainability/"
def out(name, caption, body, source=""):
    save(D+name+".svg", canvas(caption, body + (label(1150, 650, "Source: "+source, 14, 600, MUTED, "end") if source else "")))

b = title("The three pillars of sustainability", "A strong business stands on all three")
b += icon_cards([("Environment", "Water, chemicals, energy, carbon, waste and nature", tree(), GREEN),
                 ("People", "Safe factories, fair pay, reasonable hours, respect", worker(), DENIM),
                 ("Business", "Steady profit, honest trade, long-term customers", coin(), GOLD)], y=135, h=350, icon_y=90, size=21, head=30)
b += f'<rect x="150" y="515" width="900" height="54" rx="27" fill="{INK}"/>' + label(600, 550, "Remove one pillar and the other two become weak", 23, 800, "#fff")
out("01-three-pillars", "Three pillars", b)

b = title("Where the impacts happen", "Main sustainability questions at each stage of a garment")
b += icon_cards([("Fibre", "Farming, water, pesticides, oil use", cotton(), GREEN),
                 ("Yarn", "Electricity for spinning, cotton dust", cone(), DENIM),
                 ("Fabric and dyeing", "Water, steam, chemicals, wastewater", beaker(), RED),
                 ("Garment making", "Safety, pay, hours, cutting waste", g(0, -12, .82, tshirt(SKY)), SKY),
                 ("Use and end", "Washing, short life, landfill", box(), GOLD)], y=145, h=400, arrows=True, size=18, head=22)
out("01-impacts-by-stage", "Impacts by stage", b)

b = title("Four reasons a textile business should care", "Good practice is also good business")
b += icon_cards([("Lower bills", "Less water, steam and power wasted for every kilo", bulb(), GOLD),
                 ("Buyer access", "Brands ask for data, audits and certificates", tag("BUYER OK"), DENIM),
                 ("Ready for law", "New UK and EU rules reach suppliers through buyers", paper(), GREEN),
                 ("Lower risk", "Fewer accidents, fines, strikes and lost orders", worker(RED), RED)], y=145, h=400, size=20, head=25)
out("01-why-it-pays", "Why it pays", b)
