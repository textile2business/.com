# Pictures for Textile Basics lesson 18 (Fabric finishing: softening, shrink control and special finishes).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-18.py
# Facts: CottonWorks "Chemical finishing"; Cotton Incorporated TRI 3006 (napping) and TRI 3001; NPTEL "Mechanical finishing"; Textile World 2018 (compressive shrinking).
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"
src = lambda t: label(1160, 650, t, 14, 600, MUTED, "end")

# 1. Overview
b = title("What can finishing change?", "Four jobs that turn dyed fabric into fabric a customer wants to wear")
beads = f'<rect x="-84" y="34" width="168" height="18" rx="6" fill="{GREEN}"/>' + "".join(f'<circle cx="{x}" cy="{34-r*.8:.0f}" r="{r}" fill="{SKY}"/><circle cx="{x-r*.35:.0f}" cy="{34-r*1.15:.0f}" r="{r*.22:.0f}" fill="#fff"/>' for x, r in ((-50, 18), (2, 26), (54, 15)))
size = f'<rect x="-80" y="-55" width="160" height="110" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 6"/><rect x="-66" y="-42" width="132" height="84" rx="4" fill="{DENIM}"/>' + label(0, 9, "Stable", 25, 800, "#fff")
shine = f'<rect x="-72" y="-55" width="144" height="110" rx="6" fill="{GOLD}"/><path d="M-50,55 L10,-55 H42 L-18,55z M-4,55 L56,-55 H66 L6,55z" fill="#fff" opacity=".55"/>'
items = [("Feel", "Soft, fluffy or crisp", g(0, 20, .9, pile_side(28, 52, 46, 180)), "Softener, raising", SKY),
         ("Size", "Less shrinking in the wash", size, "Pre-shrinking", DENIM),
         ("Look", "Smooth and shiny, or matt", shine, "Calendering, shearing", BROWN),
         ("Performance", "Extra jobs the fabric can do", beads, "Water repellent", GREEN)]
for k, (n, how, pic, use, c) in enumerate(items):
    x = 40 + k*288; cx = x+128
    b += card(x, 135, 256, 455, top=c) + label(cx, 190, n, 30, 800, c) + g(cx, 300, 1.1, pic) + wrap_label(cx, 418, how, 226, 20, 600, INK)
    b += f'<line x1="{x+24}" y1="482" x2="{x+232}" y2="482" stroke="#e4e0d6" stroke-width="2"/>' + label(cx, 512, "Example", 16, 700, MUTED) + label(cx, 548, use, 19, 800)
b += src("Sources: CottonWorks; Cotton Incorporated; NPTEL")
save(D+"18-what-finishing-does.svg", canvas("What fabric finishing changes", b))

# 2. Mechanical surface finishes, side view
b = title("Four ways to change the surface", "The fabric seen from the side, before and after")
plain = pile_side(2, 9, 16)
long = pile_side(20, 52, 46, lean=16, seed=8)
items = [("Raising", "Fine wires pull the fibres up", plain, long, "Fluffy and warm", RED),
         ("Sueding", "A rough surface rubs the fabric", plain, pile_side(9, 17, 80, lean=4), "Short, soft, like suede", BROWN),
         ("Shearing", "A spiral blade trims the fibres", long, pile_side(29, 31, 50, lean=5), "Even and neat", GREEN),
         ("Calendering", "Rollers press the fabric", woven_side(7, 26, 10), woven_side(7, 26, 10, flat=.5), "Flatter and smoother", DENIM)]
for k, (n, how, a, z, res, c) in enumerate(items):
    x = 40 + k*288; cx = x+128; dy = 0 if n != "Calendering" else -8
    b += card(x, 135, 256, 455, top=c) + label(cx, 186, n, 27, 800, c) + wrap_label(cx, 216, how, 226, 18, 600, INK)
    b += label(x+20, 282, "Before", 16, 700, MUTED, "start") + g(cx, 348+dy, 1.05, a) + arrow(cx, 384, cx, 420, 4)
    b += label(x+20, 438, "After", 16, 700, MUTED, "start") + g(cx, 512+dy, 1.05, z) + label(cx, 570, res, 19, 800)
b += src("Sources: Cotton Incorporated; NPTEL. Simplified")
save(D+"18-surface-finishes.svg", canvas("Mechanical surface finishes", b))

# 3. Compressive shrinking
b = title("How pre-shrinking works", "A rubber belt makes the fabric shorter before the customer washes it")
def belt(w, h): return f'<rect x="{-w/2}" y="0" width="{w}" height="{h}" rx="8" fill="#555b67"/>' + "".join(f'<line x1="{-w/2+w*k/8:.1f}" y1="6" x2="{-w/2+w*k/8:.1f}" y2="{h-6}" stroke="#a9afba" stroke-width="2"/>' for k in range(1, 8))
cards = [("Damp", "Water and steam make the fabric easy to move", DENIM), ("Squeeze", "Pressure makes the belt longer and thinner", RED),
         ("Relax", "The belt springs back and takes the fabric with it", GREEN), ("Dry", "Drying without pulling keeps it short", BROWN)]
for k, (n, t, c) in enumerate(cards):
    x = 40 + k*288; cx = x+128
    b += card(x, 135, 256, 330, top=c) + step(x+36, 180, k+1, "", c, 20) + label(x+68, 189, n, 27, 800, c, "start") + wrap_label(cx, 404, t, 236, 18, 600, INK)
    if k < 3: b += arrow(x+259, 300, x+284, 300, 3)
b += "".join(g(x, 245, .27, drop()) for x in (98, 168, 238)) + g(168, 310, 1, woven_side(7, 30))
b += f'<circle cx="456" cy="246" r="42" fill="{RED}"/>' + label(456, 252, "Hot", 18, 800, "#fff") + g(456, 306, 1, woven_side(7, 30)) + g(456, 324, 1, belt(226, 20)) + f'<circle cx="456" cy="362" r="17" fill="{GREY}"/>'
b += g(744, 284, 1, woven_side(7, 24)) + g(744, 303, 1, belt(180, 34)) + label(744, 362, "Rubber belt", 16, 700, MUTED)
b += "".join(f'<path d="M{x},228 q7,8 0,16 t0,16" fill="none" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>' for x in (980, 1032, 1084)) + g(1032, 310, 1, woven_side(7, 24))
b += card(40, 480, 1120, 118)
b += label(64, 520, "Before", 20, 800, INK, "start") + f'<rect x="190" y="502" width="680" height="24" rx="4" fill="{SKY}"/>' + label(64, 572, "After", 20, 800, INK, "start") + f'<rect x="190" y="554" width="600" height="24" rx="4" fill="{DENIM}"/>'
b += f'<line x1="870" y1="502" x2="870" y2="580" stroke="{INK}" stroke-width="2" stroke-dasharray="5 4"/>' + arrow(866, 566, 800, 566, 3) + label(892, 534, "Same yarns,", 20, 800, INK, "start") + label(892, 562, "shorter fabric", 20, 800, INK, "start")
b += src("Source: Textile World, 2018. Simplified, not to scale")
save(D+"18-pre-shrinking.svg", canvas("Compressive shrinking, step by step", b))

# 4. Pad, dry, cure
b = title("Pad, dry, cure: adding a chemical finish", "The fabric runs through in one long line")
b += card(40, 135, 1120, 270)
F = DENIM
b += f'<path d="M150,244 L232,272 L300,336 A26,26 0 0 0 340,338 L366,312 L366,240 L1060,240" fill="none" stroke="{F}" stroke-width="8" stroke-linejoin="round"/>'
b += f'<path d="M235,300 H395 V372 H235z" fill="{SKY}" opacity=".35"/><path d="M235,288 V374 H395 V288" fill="none" stroke="{INK}" stroke-width="5"/><circle cx="321" cy="326" r="20" fill="{GREY}" stroke="{INK}" stroke-width="3"/>'
b += f'<circle cx="345" cy="262" r="17" fill="{GREY}" stroke="{INK}" stroke-width="3"/><circle cx="387" cy="262" r="17" fill="{GREY}" stroke="{INK}" stroke-width="3"/>'
b += f'<circle cx="150" cy="290" r="46" fill="{F}"/><circle cx="150" cy="290" r="12" fill="{PAPER}"/>'
for x, t, c, o in ((500, "Warm", GOLD, .3), (760, "Hotter", RED, .25)):
    b += f'<rect x="{x}" y="200" width="190" height="130" rx="10" fill="{c}" opacity="{o}"/><rect x="{x}" y="200" width="190" height="130" rx="10" fill="none" stroke="{INK}" stroke-width="4"/>' + label(x+95, 302, t, 22, 800)
b += f'<circle cx="1060" cy="286" r="46" fill="{F}"/><circle cx="1060" cy="286" r="12" fill="{PAPER}"/>'
for x, t, s, c in ((315, "1. Pad", "", DENIM), (595, "2. Dry", "", BROWN), (855, "3. Cure", "", RED)): b += label(x, 180, t, 26, 800, c)
b += label(150, 180, "Dyed fabric", 19, 700, MUTED) + label(1060, 180, "Finished", 19, 700, MUTED)
b += label(315, 395, "Dip and squeeze", 17, 700) + label(595, 360, "Water leaves", 17, 700) + label(855, 360, "Finish is fixed", 17, 700)
ex = [("Softener", "Smooth, silky feel", g(6, -4, .62, roll(SKY)), SKY), ("Easy care", "Fewer creases", g(-62, -4, .58, crease_cloth()) + arrow(-16, -4, 16, -4, 3) + g(62, -4, .58, crease_cloth(creased=False)), DENIM),
      ("Water repellent", "Water sits in beads", g(0, 0, .62, beads), GREEN), ("Soil release", "Dirt washes out", g(0, -8, .44, tshirt("#fff").replace('fill="#fff"', f'fill="#fff" stroke="{INK}" stroke-width="5"')), BROWN)]
for k, (n, t, pic, c) in enumerate(ex):
    x = 40 + k*284; b += card(x, 422, 268, 172) + f'<rect x="{x}" y="422" width="268" height="8" rx="4" fill="{c}"/>' + g(x+134, 482, 1, pic) + label(x+134, 552, n, 22, 800, c) + label(x+134, 579, t, 17, 600)
b += src("Sources: CottonWorks; Cotton Incorporated. Simplified")
save(D+"18-pad-dry-cure.svg", canvas("How chemical finishes are added", b))
