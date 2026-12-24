# Figures for Textile and Business Sustainability lesson 4 (Energy and carbon).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-business-sustainability-04.py
# Facts: Apparel Impact Institute, Taking Stock 2026 (2024 data); GHG Protocol; MIT Technology Review Dec 2025
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-business-sustainability/"
def out(name, caption, body, source=""):
    save(D+name+".svg", canvas(caption, body + (label(1150, 650, "Source: "+source, 14, 600, MUTED, "end") if source else "")))

b = title("Where clothing's carbon comes from", "Share of apparel supply chain emissions in 2024, about 1 billion tonnes")
b += bars([("Fabric mills, dyeing", "Tier 2", 51, "51%", RED), ("Raw materials", "Tier 4", 26, "26%", GREEN),
           ("Spinning yarn", "Tier 3", 14.5, "14.5%", DENIM), ("Cutting and sewing", "Tier 1", 8.5, "8.5%", SKY)], y=160, rh=100)
out("04-carbon-by-tier", "Carbon by supply chain tier", b, "Apparel Impact Institute, 2026")

b = title("Scope 1, 2 and 3", "Three groups used to count a company's greenhouse gases")
b += icon_cards([("Scope 1", "What you burn yourself: gas or diesel in boilers, generators and your own trucks", factory(RED), RED),
                 ("Scope 2", "Energy you buy: electricity, steam or heat from someone else", bulb(), GOLD),
                 ("Scope 3", "Everything else in your chain: fabric, freight, waste and more", ship(DENIM), DENIM)], y=145, h=350, icon_y=100, size=21, head=30)
b += f'<rect x="130" y="518" width="940" height="50" rx="25" fill="{INK}"/>' + label(600, 551, "A factory's Scope 1 and 2 are part of its buyer's Scope 3", 22, 800, "#fff")
out("04-three-scopes", "Scopes 1, 2 and 3", b, "GHG Protocol")

b = title("Cutting energy: start with the cheap steps", "Work from left to right")
b += icon_cards([("1. Measure", "Meter each floor. Track kWh for every kilo or piece.", magnifier(), DENIM),
                 ("2. Stop waste", "Fix steam and air leaks. Insulate pipes. Switch off.", scissors(), RED),
                 ("3. Upgrade", "LED lights, servo motors, heat recovery, daylight.", bulb(), GOLD),
                 ("4. Go cleaner", "Rooftop solar and cleaner fuel for heat.", sun(), GREEN)], y=145, h=400, arrows=True, size=20, head=24)
out("04-energy-steps", "Energy saving steps", b)
