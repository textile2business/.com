# Figures for Textile Basics lesson 5 (Polyester and nylon). Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-05.py
# Facts: Textile Exchange Materials Market Report 2025 (2024 data); Coats "Know About Textile Fibres";
# Science History Institute (nylon); Calico Printers' Association / Whinfield & Dickson (polyester, 1941).
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"

# 1. Overview: polyester and nylon
b = title("Polyester and nylon", "The two big synthetic fibres, both made from oil-based chemicals")
cards = [(60, DENIM, "Polyester", "PET: terephthalic acid + ethylene glycol",
          ["strong, keeps its shape", "dries fast, few creases", "T-shirts, sportswear, fleece"], "About 59% of all fibre made in 2024"),
         (620, GREEN, "Nylon (polyamide)", "nylon 6,6 and nylon 6",
          ["very strong and stretchy", "hard-wearing (abrasion)", "leggings, hosiery, swimwear"], "About 5% of all fibre made in 2024")]
for x, c, name, chem, pts, share in cards:
    b += card(x, 140, 520, 455, top=c)
    b += g(x+90, 270, 0.75, bottle(GOLD)) + arrow(x+150, 270, x+190, 270, 4) + g(x+260, 270, 0.6, chips()) + arrow(x+320, 270, x+360, 270, 4) + g(x+430, 270, 0.7, cone(c))
    b += label(x+90, 360, "oil", 16, 600, MUTED) + label(x+260, 360, "polymer chips", 16, 600, MUTED) + label(x+430, 360, "filament yarn", 16, 600, MUTED)
    b += label(x+260, 410, name, 30, 800, c) + label(x+260, 440, chem, 17, 600, MUTED)
    for k, t in enumerate(pts): b += label(x+260, 470 + k*25, "\u2022 " + t, 18, 500)
    b += f'<rect x="{x+40}" y="545" width="440" height="38" rx="20" fill="{c}"/>' + label(x+260, 571, share, 18, 800, "#fff")
b += label(1150, 650, "Source: Textile Exchange", 14, 600, MUTED, "end")
save(D+"05-polyester-and-nylon.svg", canvas("Polyester and nylon", b))

# 2. Melt spinning flow (NPTEL melt spinning notes)
b = title("How synthetic fibre is made: melt spinning", "Polyester and nylon are both made this way")
steps = [("Chemicals", "from oil", g(0, 0, 0.5, barrel()), GOLD),
         ("Polymer", "joined into chips", g(0, 0, 0.55, chips()), GREY),
         ("Melt", "chips are melted", g(0, 0, 0.5, f'<rect x="-70" y="-40" width="140" height="80" rx="10" fill="{RED}"/><path d="M-50,-10 q12,-20 24,0 t24,0 t24,0 t24,0" stroke="#fff" stroke-width="5" fill="none"/>'), RED),
         ("Spinneret", "pushed through holes", g(0, -5, 0.6, spinneret()), SKY),
         ("Cool", "cold air sets it", g(0, 0, 0.5, f'<path d="M-60,-30 h90 a20,20 0 1 0 -20,-20 M-60,0 h120 a20,20 0 1 1 -20,20 M-60,30 h70" stroke="{SKY}" stroke-width="10" fill="none" stroke-linecap="round"/>'), SKY),
         ("Draw", "stretched to make it strong", g(0, 0, 0.55, rollers(DENIM)), DENIM)]
for i, (n, sub, icon, c) in enumerate(steps):
    x = 125 + i*190
    b += card(x-85, 140, 170, 270, top=c)
    b += step(x, 185, str(i+1), "", c, 20)
    b += g(x, 270, 1, icon)
    b += label(x, 352, n, 23, 800)
    words = sub.split(" ")
    if len(sub) > 18:
        mid = len(words)//2
        b += label(x, 378, " ".join(words[:mid]), 15, 600, MUTED) + label(x, 397, " ".join(words[mid:]), 15, 600, MUTED)
    else:
        b += label(x, 380, sub, 15, 600, MUTED)
    if i < 5: b += arrow(x+87, 275, x+103, 275, 4)
b += card(40, 430, 545, 150, top=DENIM)
b += g(120, 505, 0.6, cone(DENIM))
b += label(190, 485, "Filament yarn", 22, 800, INK, "start") + label(190, 515, "long continuous strands, e.g. for", 16, 500, MUTED, "start") + label(190, 539, "sportswear, linings, leggings", 16, 500, MUTED, "start")
b += card(615, 430, 545, 150, top=GREEN)
b += g(690, 505, 0.6, scissors())
b += label(765, 485, "Staple fibre", 22, 800, INK, "start") + label(765, 515, "cut into short lengths and spun,", 16, 500, MUTED, "start") + label(765, 539, "often blended with cotton (poly-cotton)", 16, 500, MUTED, "start")
save(D+"05-melt-spinning.svg", canvas("Melt spinning", b))

# 3. World fibre share 2024 (Textile Exchange Materials Market Report 2025)
b = title("Synthetics lead world fibre production", "Share of about 132 million tonnes of fibre made in 2024")
bars = [("Polyester", 59, DENIM), ("Cotton", 19, GOLD), ("Nylon (polyamide)", 5, GREEN), ("All other fibres", 17, GREY)]
for i, (n, v, c) in enumerate(bars):
    y = 160 + i*78
    b += label(270, y+36, n, 22, 800, INK, "end")
    b += f'<rect x="290" y="{y+8}" width="{v*12}" height="44" rx="8" fill="{c}"/>'
    b += label(300 + v*12, y+40, f"{v}%", 24, 800, INK, "start")
b += card(60, 480, 1080, 105, top=SKY)
b += g(130, 532, 0.45, f'<rect x="-14" y="-80" width="28" height="22" rx="4" fill="{INK}"/><path d="M-14,-58 H14 L34,-24 V70 H-34 V-24z" fill="{SKY}" opacity=".75"/><path d="M-34,10 H34" stroke="#fff" stroke-width="4"/>')
b += label(190, 520, "Recycled polyester: about 12% of all polyester in 2024", 21, 800, INK, "start")
b += label(190, 552, "and about 98% of it is made from used plastic bottles, not old clothes", 18, 600, MUTED, "start")
b += label(1150, 650, "Source: Textile Exchange Materials Market Report 2025", 14, 600, MUTED, "end")
save(D+"05-world-fibre-share.svg", canvas("World fibre production 2024", b))

# 4. Polyester vs nylon comparison (Coats; Science History Institute; Whinfield & Dickson)
b = title("Polyester vs nylon at a glance", "A quick guide for merchandisers")
b += card(40, 135, 1120, 455)
b += f'<rect x="40" y="135" width="1120" height="54" rx="14" fill="{INK}"/>'
b += label(200, 170, "", 19, 800, "#fff") + label(580, 170, "Polyester", 21, 800, "#fff") + label(950, 170, "Nylon", 21, 800, "#fff")
rows = [("First made", "1941, Accrington, England", "1935, DuPont, USA"),
        ("Made from", "terephthalic acid + glycol", "6,6: adipic acid + diamine; 6: caprolactam"),
        ("Takes up moisture", "very little (about 0.4-0.8%)", "more (about 4-4.5%)"),
        ("Melts at about", "249\u00b0C (PET)", "250\u00b0C (6,6), 215\u00b0C (6)"),
        ("Best for", "everyday basics, blends, fleece", "stretch, hosiery, swim, bags")]
for r, (h, a, n) in enumerate(rows):
    y = 190 + r*80
    if r % 2: b += f'<rect x="42" y="{y}" width="1116" height="80" fill="#f7f4ec"/>'
    b += label(70, y+48, h, 19, 800, INK, "start")
    b += label(580, y+48, a, 19, 600, DENIM)
    b += label(950, y+48, n, 17 if len(n) > 32 else 19, 600, GREEN)
save(D+"05-polyester-vs-nylon.svg", canvas("Polyester vs nylon", b))
print("done")
