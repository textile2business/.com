# Figures for Textile and Business Sustainability lesson 5 (People and fair work).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-business-sustainability-05.py
# Facts: OECD garment due diligence guidance; ILO living wage agreement 2024; IndustriALL (Rana Plaza, Accord)
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-business-sustainability/"
def out(name, caption, body, source=""):
    save(D+name+".svg", canvas(caption, body + (label(1150, 650, "Source: "+source, 14, 600, MUTED, "end") if source else "")))

b = title("What fair work looks like in a factory", "Six things every buyer and owner should check")
items = [("Safe building", "Clear exits, fire drills, sound structure", factory(), DENIM), ("Fair pay", "On time, in full, with overtime", coin(), GOLD),
         ("Fair hours", "Overtime is limited and by choice", bulb(SKY), SKY), ("No child or forced labour", "Check ages. Never hold papers.", paper(RED, "!"), RED),
         ("A voice", "Unions, committees, complaint box", worker(GREEN), GREEN), ("Respect", "No abuse or harassment", worker(), DENIM)]
for k, (t, sub, icon, c) in enumerate(items):
    x, y = 40+(k%3)*380, 135+(k//3)*222
    b += card(x, y, 360, 206, top=c) + g(x+75, y+108, .68, icon) + wrap_label(x+145, y+(88 if len(t) < 18 else 72), t, 205, 23, 800, INK, "start") + wrap_label(x+145, y+(122 if len(t) < 18 else 140), sub, 205, 18, 600, MUTED, "start")
out("05-fair-work", "Fair work checklist", b)

b = title("Due diligence in six steps", "The OECD method for garment and footwear supply chains")
st = [("1. Commit", "Put responsible business into policy", paper(DENIM), DENIM), ("2. Find", "Identify harm in your chain", magnifier(), SKY), ("3. Act", "Stop, prevent or reduce it", scissors(), RED),
      ("4. Track", "Check that the fix works", paper(GOLD), GOLD), ("5. Tell", "Report openly on what you did", tag("REPORT"), GREEN), ("6. Repair", "Help put the harm right", needle(), BROWN)]
for k, (t, sub, icon, c) in enumerate(st):
    col = k if k < 3 else 5-k; x, y = 40+col*395, 135+(k//3)*225
    b += card(x, y, 330, 195, top=c) + g(x+68, y+103, .58, icon) + label(x+135, y+90, t, 26, 800, INK, "start") + wrap_label(x+135, y+120, sub, 185, 18, 600, MUTED, "start")
    if k in (0, 1): b += arrow(x+336, y+98, x+388, y+98, 4)
    if k in (3, 4): b += arrow(x-6, y+98, x-58, y+98, 4)
b += arrow(995, 334, 995, 355, 4)
out("05-six-steps", "Due diligence in six steps", b, "OECD")

b = title("Minimum wage and living wage", "They sound alike, but they answer different questions")
for x, c, t, q, l1, l2 in [(40, GOLD, "Minimum wage", "What does the law say?", "The lowest pay allowed by law", "Set by government, often after talks with owners and workers"),
                           (615, GREEN, "Living wage", "What does a decent life cost?", "Enough for a family to live decently", "Based on local living costs, for normal working hours")]:
    b += card(x, 135, 545, 420, top=c) + g(x+272, 220, .7, coin(c)) + label(x+272, 325, t, 34, 800) 
    b += f'<rect x="{x+40}" y="350" width="465" height="52" rx="12" fill="{INK}"/>' + label(x+272, 384, q, 23, 800, "#fff")
    b += wrap_label(x+272, 442, l1, 490, 20, 700) + wrap_label(x+272, 485, l2, 470, 19, 600, MUTED)
out("05-minimum-vs-living", "Minimum wage and living wage", b, "ILO")
