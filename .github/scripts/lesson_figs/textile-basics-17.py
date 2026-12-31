# Pictures for Textile Basics lesson 17 (Printing methods: screen, rotary, digital and more).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-17.py
# Facts: CottonWorks "Cotton printing types and techniques" and "Printing process"; INFLIBNET "Textile printing"; FESPA 2021 (rotary vs digital).
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"
src = lambda t: label(1160, 650, t, 14, 600, MUTED, "end")
UND = "#f0e6cc"; UNL = "#a8946a"

# 1. Overview
b = title("Four ways to print a fabric", "Each one puts colour only where the design needs it")
items = [("Flat screen", "Paste goes through a flat stencil", flat_screen(RED), "Towels, flags, T-shirts", RED),
         ("Rotary screen", "The screen is a turning cylinder", rotary_screen(DENIM), "Large orders", DENIM),
         ("Digital inkjet", "Tiny ink drops, no screens", inkjet_head(), "Samples, small runs", GREEN),
         ("Transfer", "Heat moves the design from paper", heat_press(), "Polyester, logos", BROWN)]
for k, (n, how, pic, use, c) in enumerate(items):
    x = 40 + k*288; cx = x+128
    b += card(x, 135, 256, 455, top=c) + label(cx, 188, n, 28, 800, c) + g(cx, 300, 1.05, pic) + wrap_label(cx, 418, how, 226, 20, 600, INK)
    b += f'<line x1="{x+24}" y1="482" x2="{x+232}" y2="482" stroke="#e4e0d6" stroke-width="2"/>' + label(cx, 512, "Often used for", 16, 700, MUTED) + label(cx, 548, use, 19, 800)
b += src("Sources: CottonWorks; INFLIBNET")
save(D+"17-printing-methods.svg", canvas("Four textile printing methods", b))

# 2. Rotary screen printing, side view
b = title("Inside a rotary screen printing machine", "One screen for each colour. The fabric never stops")
b += card(40, 135, 1120, 300)
b += f'<rect x="120" y="356" width="960" height="44" rx="22" fill="#fff" stroke="{INK}" stroke-width="6"/><circle cx="142" cy="378" r="14" fill="{GREY}"/><circle cx="1058" cy="378" r="14" fill="{GREY}"/>'
b += f'<rect x="60" y="343" width="1080" height="10" fill="{UND}" stroke="{UNL}" stroke-width="2"/>' + label(600, 386, "Moving rubber blanket", 18, 700, MUTED)
S = [(300, RED, "Red screen"), (600, GOLD, "Yellow screen"), (900, GREEN, "Green screen")]
for x, c, n in S:
    b += f'<circle cx="{x}" cy="277" r="62" fill="#fff" stroke="{INK}" stroke-width="5" stroke-dasharray="9 5"/>'
    b += f'<path d="M{x-46},313 A58,58 0 0 0 {x+4},335 L{x+4},313z" fill="{c}"/><path d="M{x},262 L{x+10},332" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><circle cx="{x}" cy="258" r="11" fill="{GREY}" stroke="{INK}" stroke-width="3"/>'
    b += label(x, 192, n, 21, 800, c if c != GOLD else BROWN)
b += label(438, 238, "Squeegee", 17, 700, MUTED) + f'<path d="M398,240 L312,290" stroke="{MUTED}" stroke-width="2"/>' + label(182, 238, "Paste", 17, 700, MUTED) + f'<path d="M196,246 L274,318" stroke="{MUTED}" stroke-width="2"/>'
b += arrow(990, 312, 1090, 312, 4) + label(1040, 296, "Fabric", 18, 800)
for x, args, t in ((150, (None, None, None), "Start: plain fabric"), (450, (RED, None, None), "After red"), (750, (RED, GOLD, None), "After yellow"), (1050, (RED, GOLD, GREEN), "After green")):
    b += f'<rect x="{x-80}" y="455" width="160" height="112" rx="6" fill="#fff" stroke="{UNL}" stroke-width="3"/>' + g(x, 492, 1.25, flower(*args, 20)) + label(x, 598, t, 20, 800)
for x in (238, 538, 838): b += arrow(x, 511, x+118, 511, 4)
b += src("Source: CottonWorks. Simplified")
save(D+"17-rotary-screen.svg", canvas("Rotary screen printing", b))

# 3. Styles
b = title("Three ways to get a pattern", "Start with the fabric on the left and finish on the right")
W = "#fdfbf4"; N = "#1d3f73"
def swatch(ground, petal, centre, t, x, y): return g(x, y, 1, print_cloth(ground, petal, centre, 104)) + label(x, y+74, t, 17, 700, MUTED)
rows = [("Direct", "Print colour on light fabric", RED, [(W, None, None, "Light fabric"), (W, RED, GOLD, "Print and fix")]),
        ("Discharge", "Dye first, then remove colour", DENIM, [(W, None, None, "Light fabric"), (N, None, None, "Dye it dark"), (N, W, W, "Print removes dye")]),
        ("Resist", "Block first, then dye", GREEN, [(W, None, None, "Light fabric"), (W, "#cfc6ae", "#cfc6ae", "Print a blocker"), (N, W, W, "Dye and wash")])]
for r, (n, s, c, st) in enumerate(rows):
    y = 132 + r*156; b += card(40, y, 1120, 146) + f'<rect x="40" y="{y}" width="8" height="146" rx="4" fill="{c}"/>'
    b += label(72, y+64, n, 28, 800, c, "start") + label(72, y+96, s, 19, 600, INK, "start")
    for k, (gr, p, ce, t) in enumerate(st):
        x = 510 + k*250; b += swatch(gr, p, ce, t, x, y+62)
        if k < len(st)-1: b += arrow(x+70, y+62, x+176, y+62, 4)
b += src("Sources: INFLIBNET; CottonWorks. Simplified")
save(D+"17-printing-styles.svg", canvas("Direct, discharge and resist", b))

# 4. Pigment vs reactive
b = title("Pigment print or reactive dye print?", "Cut through one cotton yarn and look at where the colour sits")
import random
def yarn(kind):
    q = random.Random(4); pts = [(0, 0)] + [(46*math.cos(a*math.pi/3), 46*math.sin(a*math.pi/3)) for a in range(6)]
    s = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="{"#7ea6d6" if kind == "dye" else UND}" stroke="{DENIM if kind == "dye" else UNL}" stroke-width="3"/>' for x, y in pts)
    if kind == "dye":
        s += "".join(f'<circle cx="{x+q.uniform(-13,13):.1f}" cy="{y+q.uniform(-13,13):.1f}" r="3.4" fill="{DENIM}"/>' for x, y in pts for _ in range(7))
        return s
    s += f'<path d="M-74,-14 C-66,-62 -34,-78 0,-78 C34,-78 66,-62 74,-14" fill="none" stroke="#bcd6ee" stroke-width="22" stroke-linecap="round"/>'
    for a in range(196, 345, 9): s += f'<circle cx="{76*math.cos(math.radians(a)):.1f}" cy="{78*math.sin(math.radians(a))+4:.1f}" r="4.6" fill="{DENIM}"/>'
    return s
for x, n, kind, line, st, pts, c in ((40, "Pigment", "pig", "Glued on the surface by a binder", ["Print", "Dry", "Cure"], ["Works on cotton and blends", "Can feel stiffer", "Weaker when rubbed"], RED),
                                  (610, "Reactive dye", "dye", "Colour goes into the cotton fibre", ["Print", "Dry", "Steam", "Wash"], ["For cotton, viscose, lyocell", "Softer feel", "Good wash fastness"], DENIM)):
    b += card(x, 135, 550, 460, top=c) + label(x+275, 185, n, 30, 800, c) + g(x+130, 300, 1.12, yarn(kind)) + label(x+275, 418, line, 21, 800)
    for k, t in enumerate(pts): b += f'<circle cx="{x+246}" cy="{253+k*46}" r="6" fill="{c}"/>' + label(x+262, 260+k*46, t, 19, 700, INK, "start")
    b += label(x+275, 468, "Steps", 17, 700, MUTED); w = 104; gp = 28; m = len(st); x0 = x+275-(m*w+(m-1)*gp)/2
    for k, t in enumerate(st):
        xx = x0+k*(w+gp); b += f'<rect x="{xx}" y="488" width="{w}" height="58" rx="12" fill="{UND}"/>' + label(xx+w/2, 525, t, 21, 800)
        if k < m-1: b += arrow(xx+w+3, 517, xx+w+gp-3, 517, 3)
b += src("Source: CottonWorks. Simplified")
save(D+"17-pigment-vs-reactive.svg", canvas("Pigment and reactive prints", b))
