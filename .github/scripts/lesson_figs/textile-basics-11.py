# Figures for Textile Basics lesson 11 (Knitting basics: weft knit and warp knit).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-11.py
# Facts: Cotton Incorporated CottonWorks "Knitting" and "Knit machinery" (courses, wales, stretch, cut edges, uses, machines);
# NPTEL "Sequence of loop formation" (latch needle steps) and "Introduction and basic concepts" (one package or a warp beam);
# Wikipedia "Warp knitting" (zigzag path, tricot, raschel lace).
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"
src = lambda t: label(1160, 650, t, 14, 600, MUTED, "end")

# 1. Overview: weft knit and warp knit
b = title("Two ways to knit a fabric", "Follow the gold yarn in each picture")
for x, n, t, pic, l1, l2, l3, c in [
    (40, "Weft knit", "the yarn runs across the fabric", weft_loops(lambda r, c: GOLD if r == 1 else DENIM, 5, 4),
     "One yarn makes a whole row of loops", "Stretchy, especially across the width", "T-shirts, polos, sweaters", DENIM),
    (610, "Warp knit", "the yarns run along the fabric", warp_loops(lambda k: GOLD if k == 1 else GREEN, 5, 4),
     "Each yarn zigzags up the fabric", "Edges do not curl or fray when cut across", "Swimwear, lingerie, lace", GREEN)]:
    b += card(x, 132, 550, 460, top=c) + label(x+275, 180, n, 30, 800, c) + label(x+275, 208, t, 18, 600, MUTED)
    b += g(x+65, 226, 1, pic)
    b += label(x+275, 500, l1, 20, 700) + label(x+275, 531, l2, 19, 600) + label(x+275, 570, l3, 19, 700, c)
b += src("Sources: Cotton Incorporated; Wikipedia")
save(D+"11-weft-and-warp-knit.svg", canvas("Weft knit and warp knit", b))

# 2. Courses and wales
b = title("Courses and wales", "The same knitted fabric twice: count the rows, then count the columns")
for x, n, t1, t2, f, c, key in [
    (40, "Course", "A row of loops across the width", "Like a pick in a woven fabric", lambda r, c: GOLD if r == 2 else DENIM, BROWN, "c1"),
    (610, "Wale", "A column of loops along the length", "Like an end in a woven fabric", lambda r, c: RED if c == 2 else DENIM, RED, "c2")]:
    b += card(x, 132, 550, 460, top=c) + label(x+275, 182, n, 30, 800, c)
    b += g(x+65, 206, 1, weft_loops(f, 5, 5, 84, 58, 11, key))
    b += label(x+275, 536, t1, 21, 700) + label(x+275, 568, t2, 19, 600, MUTED)
b += src("Sources: Cotton Incorporated; NPTEL")
save(D+"11-courses-and-wales.svg", canvas("Courses and wales", b))

# 3. How a latch needle makes a loop
b = title("How a needle makes a loop", "A latch needle seen from the side: blue is the old loop, gold is the new yarn")
ring = lambda x, y, rx=24: (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="9" fill="none" stroke="{SKY}" stroke-width="8"/>')
half = lambda x, y, rx=24: f'<path d="M{x-rx},{y} A{rx},9 0 0 0 {x+rx},{y}" fill="none" stroke="{SKY}" stroke-width="8"/>'
dot = lambda x, y: f'<circle cx="{x}" cy="{y}" r="10" fill="{GOLD}" stroke="{INK}" stroke-width="2.5"/>'
for k, (n, t, top, latch, old, yarn, d) in enumerate([
    ("Start", "The old loop sits inside the hook", 260, "open", 292, None, 0),
    ("Rise", "The needle goes up. The old loop slides below the latch", 215, "open", 370, None, -1),
    ("Catch", "The needle comes down and hooks the new yarn", 240, "open", 370, (16, 256), 1),
    ("Pull through", "The latch shuts. The old loop slips off over the new one", 285, "closed", 275, (16, 301), 1)]):
    x = 40 + k*285; cx = x + 118; c = (DENIM, GREEN, BROWN, RED)[k]
    b += card(x, 132, 265, 460, top=c) + step(x+36, 176, k+1, "", c, 21) + label(x+68, 184, n, 24, 800, c, "start")
    b += ring(cx+(14 if k in (0, 3) else 0), old, 30 if k == 3 else 26)
    b += g(cx, top, 1, latch_needle(latch, h=480-top))
    b += half(cx+(14 if k in (0, 3) else 0), old, 30 if k == 3 else 26)
    if yarn: b += dot(cx+yarn[0], yarn[1])
    if d: b += arrow(x+215, 390 if d > 0 else 450, x+215, 450 if d > 0 else 390, 4, c)
    b += wrap_label(x+132, 517, t, 222, 18, 600)
b += src("Source: NPTEL (simplified)")
save(D+"11-loop-formation.svg", canvas("Making a loop with a latch needle", b))

# 4. Comparison table
b = title("Weft knit or warp knit?", "The main differences at a glance")
b += table(("", "Weft knit", "Warp knit"), [
    ("Yarn path", "Across the width, one row at a time", "Along the length, in a zigzag"),
    ("Yarn supply", "Can be made from a single cone", "Many yarns wound side by side on a beam"),
    ("Needles", "Knit one after another", "All knit at the same time"),
    ("Machines", "Circular and flat-bed", "Tricot and raschel"),
    ("Stretch", "More across the width", "More along the length"),
    ("Cut edges", "Can curl, run and unravel", "No curling or fraying when cut across"),
    ("Typical uses", "T-shirts, polos, hoodies, sweaters", "Swimwear, lingerie, sportswear, lace")], (200, 440, 480), 130, 59, 20)
b += src("Sources: Cotton Incorporated; NPTEL; Wikipedia")
save(D+"11-weft-vs-warp-table.svg", canvas("Weft knit and warp knit compared", b))
print("done")
