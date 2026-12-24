# Figures for Textile and Business Sustainability lesson 8 (Rules and your plan).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-business-sustainability-08.py
# Facts: European Commission (ESPR ban, waste directive), Directive (EU) 2024/825, Clifford Chance on Omnibus I, Delegated Regulation (EU) 2026/1560
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-business-sustainability/"
def out(name, caption, body, source=""):
    save(D+name+".svg", canvas(caption, body + (label(1150, 650, "Source: "+source, 14, 600, MUTED, "end") if source else "")))

b = title("Your sustainability plan in five steps", "A small business can start this month")
b += icon_cards([("1. Map", "List your products, suppliers and main risks", map_pin(), RED), ("2. Measure", "Water, energy, waste, safety, wages", magnifier(), DENIM),
                 ("3. Choose", "Pick three goals with a date and an owner", paper(GOLD), GOLD), ("4. Act", "Start with the cheap, quick savings", scissors(), GREEN),
                 ("5. Report", "Share results, good and bad, each year", tag("REPORT"), SKY)], y=145, h=370, arrows=True, size=19, head=23)
b += label(600, 560, "Then go back to step 2 and do it again next year", 23, 800, GREEN)
out("08-five-step-plan", "Five-step plan", b)

b = title("Key EU dates for clothing", "As known in December 2026")
b += f'<line x1="70" y1="335" x2="1150" y2="335" stroke="{INK}" stroke-width="6"/>'
for k, (d, t, c) in enumerate([("19 July 2026", "Large companies may not destroy unsold clothes", GREEN), ("27 Sept 2026", "New rules on vague green claims apply", GREEN),
                               ("2027", "Clothing design rules expected, not final", GOLD), ("April 2028", "Each country must have a textile waste fee scheme", SKY),
                               ("July 2029", "Due diligence law starts for very large firms", DENIM), ("July 2030", "Unsold clothes ban covers medium companies", DENIM)]):
    x = 125+k*190; up = k % 2 == 0; y = 135 if up else 375
    b += f'<line x1="{x}" y1="{335}" x2="{x}" y2="{290 if up else 375}" stroke="{c}" stroke-width="5"/><circle cx="{x}" cy="335" r="13" fill="{c}" stroke="#fff" stroke-width="4"/>'
    cx = min(max(x, 185), 1015); b += card(cx-145, y, 290, 158, top=c) + label(cx, y+48, d, 25, 800) + wrap_label(cx, y+84, t, 260, 19, 600, MUTED)
b += f'<circle cx="60" cy="592" r="0"/>' + label(600, 575, "Green points are already in force", 19, 700, GREEN)
out("08-eu-dates", "EU dates", b, "European Commission, EU law")

b = title("A one-page scorecard", "Track a few numbers every month")
b += table(["Area", "What to measure", "Unit"], [["Water", "Water used in dyeing and washing", "litres per kg of fabric"], ["Energy", "Electricity, gas and diesel", "kWh per kg or per piece"],
    ["Waste", "Fabric lost in cutting", "% of fabric bought"], ["Safety", "Accidents and fire drills held", "number per month"],
    ["People", "Overtime and staff leaving", "hours per week, % per month"], ["Materials", "Fabric with a valid certificate", "% of fabric bought"]], [200, 510, 410], y=130, rh=66, size=20)
out("08-scorecard", "Sustainability scorecard", b)
