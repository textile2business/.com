# Pictures for Textile Basics lesson 19 (Non-woven fabrics and technical textiles).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-19.py
# Facts: EDANA "How are nonwovens made" and glossary; Techtextil application areas; mask review PMC9548449; Wikipedia "Webbing" (seat belts are flat woven webbing).
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"
src = lambda t: label(1160, 650, t, 14, 600, MUTED, "end")

# 1. Overview: two questions, three products
b = title("Two questions to ask about any textile", "How is the fabric made? And what is its main job?")
items = [("T-shirt", tshirt(SKY), "Knitted", knit(GREEN, 4, 4, 110), "Comfort and style", "Everyday clothing", GREEN),
         ("Seat belt", g(0, 0, 1.15, seat_belt()), "Woven", woven(DENIM, SKY, 5, 110), "Hold a person safely", "Technical textile", DENIM),
         ("Face mask", face_mask(), "Non-woven", g(0, 0, .6, nonwoven(GOLD, 150)), "Filter the air", "Technical textile", BROWN)]
for k, (n, pic, how, st, job, kind, c) in enumerate(items):
    x = 40 + k*384; cx = x+176
    b += card(x, 135, 352, 455, top=c) + label(cx, 184, n, 30, 800, c) + g(x+96, 290, .78, pic) + g(x+256, 282, 1, st)
    b += label(x+256, 364, how, 19, 800)
    b += f'<line x1="{x+24}" y1="396" x2="{x+328}" y2="396" stroke="#e4e0d6" stroke-width="2"/>' + label(cx, 430, "Main job", 17, 700, MUTED) + label(cx, 464, job, 23, 800)
    tech = kind.startswith("Tech")
    b += f'<rect x="{x+46}" y="500" width="260" height="52" rx="26" fill="{c if tech else "#fff"}" stroke="{c}" stroke-width="3"/>' + label(cx, 533, kind, 21, 800, "#fff" if tech else c)
b += src("Examples only")
save(D+"19-two-questions.svg", canvas("Non-woven and technical textiles", b))

# 2. Make the web, then bond it
b = title("How non-woven fabric is made", "Two big steps: lay the fibres in a web, then bond the web")
b += card(40, 130, 1120, 200)
flow = [(150, "Fibres or polymer", g(-38, 0, .62, cotton()) + g(44, 6, .62, chips())), (470, "1. Lay the web", web_side(64, 180)), (770, "2. Bond it", web_side(26, 180, DENIM, 44)), (1046, "Finished roll", g(22, 4, .72, roll(DENIM)))]
for x, t, pic in flow: b += label(x, 168, t, 23, 800) + g(x, 236, 1, pic)
for x in (286, 592, 890): b += arrow(x-12, 236, x+32, 236, 4)
b += label(470, 308, "Loose and weak", 18, 600, MUTED) + label(770, 308, "Strong enough to use", 18, 600, MUTED)
b += label(600, 366, "Four ways to bond the web", 25, 800)
def up_down(x): return f'<path d="M{x},-58 V-34 M{x-6},-50 L{x},-58 L{x+6},-50 M{x-6},-42 L{x},-34 L{x+6},-42" fill="none" stroke="{INK}" stroke-width="3"/>'
needles = f'<rect x="-76" y="-62" width="152" height="16" rx="4" fill="{GREY}"/>' + "".join(f'<path d="M{x-3},-46 H{x+3} L{x},34z" fill="{INK}"/><path d="M{x},-6 l7,-6 M{x},6 l-6,-6" stroke="{INK}" stroke-width="2.5"/>' for x in range(-60, 61, 24))
jets = f'<rect x="-76" y="-62" width="152" height="16" rx="4" fill="{GREY}"/>' + "".join(f'<line x1="{x}" y1="-46" x2="{x}" y2="20" stroke="{SKY}" stroke-width="5" stroke-linecap="round" stroke-dasharray="12 7"/>' for x in range(-60, 61, 20))
heat = f'<circle cx="0" cy="-16" r="23" fill="{RED}"/>' + label(0, -10, "Hot", 17, 800, "#fff") + f'<circle cx="0" cy="36" r="23" fill="{RED}"/>' + label(0, 42, "Hot", 17, 800, "#fff")
glue = "".join(g(x, -38, .22, drop(GOLD)) for x in (-60, -20, 20, 60)) + "".join(f'<circle cx="{x}" cy="{y}" r="5.5" fill="{GOLD}" stroke="{BROWN}" stroke-width="1.5"/>' for x, y in ((-70, 6), (-44, 16), (-18, 4), (8, 14), (34, 5), (62, 15)))
ways = [("Needles", "Barbed needles tangle the fibres", web_side(36, 180), needles, BROWN), ("Water jets", "Fine, strong jets tangle the fibres", web_side(30, 180, DENIM), jets, SKY),
        ("Heat", "Some fibres soften and stick together", web_side(18, 190, DENIM, 36), heat, RED), ("Binder", "A liquid glue joins the fibres", web_side(36, 180, DENIM), glue, GREEN)]
for k, (n, t, web, tool, c) in enumerate(ways):
    x = 40 + k*288; cx = x+128
    b += card(x, 384, 256, 210, top=c) + label(cx, 422, n, 23, 800, c) + g(cx, 490, .78, g(0, 10, 1, web) + tool) + wrap_label(cx, 560, t, 226, 17, 600)
b += src("Source: EDANA. Simplified")
save(D+"19-web-and-bond.svg", canvas("Laying and bonding a non-woven", b))

# 3. Inside a mask
b = title("Inside a disposable surgical mask", "Three non-woven layers, each with its own job")
b += card(40, 135, 330, 455) + label(205, 190, "The mask", 27, 800) + g(205, 330, 1.35, face_mask()) + wrap_label(205, 470, "It looks like one sheet, but it is a sandwich of three", 280, 21, 600, INK)
b += arrow(378, 362, 420, 362, 4)
rows = [("Outer layer", "Spunbond", "Keeps splashes out and protects the filter", DENIM, 30, 4.5), ("Middle layer", "Meltblown", "Very fine fibres catch tiny particles", RED, 230, 1.3), ("Inner layer", "Spunbond", "Soft against the skin", GREEN, 30, 4.5)]
for k, (n, kind, t, c, cnt, w) in enumerate(rows):
    y = 135 + k*156
    b += card(434, y, 726, 143) + f'<rect x="434" y="{y}" width="8" height="143" rx="4" fill="{c}"/>'
    b += f'<rect x="462" y="{y+18}" width="220" height="107" rx="8" fill="{c}" opacity=".1"/>' + g(572, y+71, 1, fibre_web(212, 100, cnt, c, w, 5+k, 84))
    b += label(708, y+44, n, 25, 800, c, "start") + label(708, y+74, kind, 20, 800, INK, "start") + wrap_label(708, y+104, t, 440, 19, 600, INK, "start")
b += src("Source: facemask review, PMC9548449, 2022. Not to scale")
save(D+"19-mask-layers.svg", canvas("Three layers of a surgical mask", b))

# 4. Twelve application areas
b = title("Where technical textiles work", "The 12 application areas used by the Techtextil trade fair")
A = [("Agrotech", "Crop covers, shade nets", jute(), GREEN), ("Buildtech", "Roof membranes, insulation", stadium(), DENIM), ("Clothtech", "Interlining, sewing thread", needle(), RED), ("Geotech", "Roads, dams, drainage", road_layers(), BROWN),
     ("Hometech", "Carpet and sofa parts", g(14, 0, .82, roll(RED)), RED), ("Indutech", "Filters, conveyor belts", air_filter(), SKY), ("Medtech", "Masks, gowns, dressings", face_mask(), DENIM), ("Mobiltech", "Seat belts, airbags", car(), RED),
     ("Oekotech", "Cleaning air and water", drop(), GREEN), ("Packtech", "Sacks, big bags", box(), BROWN), ("Protech", "Firefighter clothing", worker(), DENIM), ("Sporttech", "Outdoor and sports gear", tent(), GREEN)]
for k, (n, t, pic, c) in enumerate(A):
    x = 40 + (k % 4)*284; y = 130 + (k//4)*157
    b += card(x, y, 268, 145) + f'<rect x="{x}" y="{y}" width="8" height="145" rx="4" fill="{c}"/>' + g(x+70, y+72, .5, pic) + label(x+130, y+52, n, 22, 800, c, "start") + wrap_label(x+130, y+82, t, 134, 17, 600, INK, "start")
b += src("Areas: Techtextil (Messe Frankfurt)")
save(D+"19-twelve-areas.svg", canvas("Technical textile areas and examples", b))
