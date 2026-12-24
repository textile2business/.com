# Figures for Textile and Business Sustainability lesson 6 (Labels and honest claims).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-business-sustainability-06.py
# Facts: GOTS key features; OEKO-TEX; Textile Exchange transition page; UK CMA fashion guidance; EU Directive 2024/825
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-business-sustainability/"
def out(name, caption, body, source=""):
    save(D+name+".svg", canvas(caption, body + (label(1150, 650, "Source: "+source, 14, 600, MUTED, "end") if source else "")))

b = title("What each label really tells you", "No single label covers everything")
b += table(["Label", "What it checks", "What it does not tell you"], [
    ["OEKO-TEX STANDARD 100", "Product tested for harmful substances", "Whether the fibre is organic"],
    ["GOTS", "Organic fibre, processing, chemicals, workers", "Total carbon footprint of the garment"],
    ["OCS", "Amount of organic fibre, traced to source", "Chemicals or working conditions"],
    ["GRS", "Recycled content, plus social and chemical rules", "Whether the garment can be recycled again"],
    ["SMETA or BSCI audit", "Working conditions in one factory", "Anything about the product itself"],
    ["OEKO-TEX MADE IN GREEN", "Tested product made in audited sites", "Whether the fibre is organic"]], [330, 430, 360], y=130, rh=66, size=18)
out("06-label-guide", "Label guide", b)

b = title("How much certified fibre is needed?", "Lowest share of organic or recycled fibre for each claim")
b += bars([("GOTS organic", "top label grade", 95, "95%", GREEN), ("GOTS made with organic", "second label grade", 70, "70%", "#5e9a4a"),
           ("GRS label", "shown to shoppers", 50, "50%", DENIM), ("GRS certified", "business to business only", 20, "20%", SKY)], y=160, rh=100, top=100)
out("06-minimum-content", "Minimum certified content", b, "GOTS, Textile Exchange standards")

b = title("Say this, not that", "Clear facts are safer than big green words")
b += f'<rect x="40" y="130" width="545" height="46" rx="8" fill="{RED}"/>' + label(312, 161, "Risky", 23, 800, "#fff") + f'<rect x="615" y="130" width="545" height="46" rx="8" fill="{GREEN}"/>' + label(887, 161, "Better", 23, 800, "#fff")
for k, (bad, good) in enumerate([("Eco-friendly T-shirt", "T-shirt made with 60% recycled cotton"), ("Sustainable collection", "Every style has at least 50% organic cotton"),
                                 ("Uses less water", "50% less water than our 2024 denim range"), ("Carbon neutral jeans", "We cut factory energy use by 12% since 2024"),
                                 ("A green leaf logo we drew ourselves", "A real certificate, with its licence number")]):
    y = 188+k*78; b += card(40, y, 545, 68) + label(62, y+42, bad, 21, 700, RED, "start") + card(615, y, 545, 68) + label(637, y+42, good, 21, 700, GREEN, "start")
b += label(1150, 650, "Example claims only", 14, 600, MUTED, "end")
out("06-say-this", "Honest green claims", b)
