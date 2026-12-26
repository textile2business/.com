# Pictures for Textile Basics lesson 12 (common knit fabrics: single jersey, rib, interlock and fleece).
# Run from repo root: python3 .github/scripts/lesson_figs/textile-basics-12.py
# Facts: Cotton Incorporated CottonWorks "Single and double knits" (faces, needle beds, stretch, curl, uses, French terry, fleece);
# University of Kentucky knit fabrics guide CT-MMB-165 (curling edges, rib for trims, fleece has a single-knit base).
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/textile-basics/"
src = lambda t: label(1160, 650, t, 14, 600, MUTED, "end")

# 1. Overview: front and back of four fabrics
b = title("Four knit fabrics to know", "Look at the front, then turn the fabric over and look at the back")
J, K6, R = "PPPP", "KKKK", "KPKP"
for k, (n, f, r, t1, t2, use, c) in enumerate([
    ("Single jersey", stitches(K6), stitches(J, col=SKY), "Front and back", "look different", "T-shirts, underwear", DENIM),
    ("1x1 rib", stitches(R, col=GREEN), stitches(R, col=GREEN), "Ridges and grooves", "on both sides", "Cuffs, collars, waistbands", GREEN),
    ("Interlock", stitches("KKKKK", 8, 21, 19.5, BROWN), stitches("KKKKK", 8, 21, 19.5, BROWN), "Smooth columns", "on both sides", "Baby clothes, dresses", BROWN),
    ("Fleece", stitches(K6, col=RED), fuzz(104, 156, "#e2a9a1", hair=("#ffffff", "#f7e4e1", "#c9675b")), "Smooth front,", "soft brushed back", "Hoodies, sweatpants", RED)]):
    x = 40 + k*285; cx = x + 132
    b += card(x, 132, 265, 460, top=c) + label(cx, 184, n, 28, 800, c)
    b += g(x+20, 214, 1, f) + g(x+141, 214, 1, r) + label(x+72, 398, "Front", 18, 700, MUTED) + label(x+193, 398, "Back", 18, 700, MUTED)
    b += label(cx, 446, t1, 21, 700) + label(cx, 474, t2, 21, 700)
    b += f'<line x1="{x+30}" y1="502" x2="{x+235}" y2="502" stroke="#e4e0d6" stroke-width="2"/>' + label(cx, 545, use, 18, 700, c)
b += src("Source: Cotton Incorporated. Stitches simplified")
save(D+"12-four-knit-fabrics.svg", canvas("Four common knit fabrics", b))

# 2. Needles
b = title("One set of needles or two?", "Looking down on the machine: black dots are needles, coloured lines are yarn")
for k, (n, sub, kind, l, c) in enumerate([
    ("Single jersey", "one set of needles", "jersey", "Every needle pulls its loop the same way, so the two sides look different.", DENIM),
    ("1x1 rib", "two sets, spaced in between", "rib", "The yarn swaps from one set to the other. Loops face both ways.", GREEN),
    ("Interlock", "two sets, face to face", "interlock", "Two yarns make one full row: two 1x1 ribs locked together.", BROWN)]):
    x = 40 + k*380; cx = x + 180
    b += card(x, 132, 360, 460, top=c) + label(cx, 182, n, 28, 800, c) + label(cx, 212, sub, 19, 600, MUTED)
    b += g(cx-137.5, 340, 1.25, needle_yarn(kind, c1=c))
    if kind != "jersey": b += label(cx, 252, "Dial needles", 16, 700, MUTED) + label(cx, 442, "Cylinder needles", 16, 700, MUTED)
    else: b += label(cx, 395, "Cylinder needles", 16, 700, MUTED)
    b += wrap_label(cx, 492, l, 320, 20, 600)
b += src("Source: Cotton Incorporated (simplified)")
save(D+"12-needle-beds.svg", canvas("How the needles make each fabric", b))

# 3. French terry to fleece
b = title("From French terry to fleece", "The fabric seen from the side: blue is the outside of the sweatshirt, gold is the inside")
wire = f'<circle r="44" fill="{GREY}" stroke="{INK}" stroke-width="4"/><circle r="9" fill="{INK}"/>' + "".join(f'<line x1="{44*math.cos(a):.1f}" y1="{44*math.sin(a):.1f}" x2="{58*math.cos(a+.18):.1f}" y2="{58*math.sin(a+.18):.1f}" stroke="{INK}" stroke-width="3"/>' for a in [i*math.pi/14 for i in range(28)])
for k, (n, sub, pic, l, c) in enumerate([
    ("French terry", "also called loopback", g(42, 300, 1, loopback()), "Smooth jersey front. Loops of yarn on the back.", DENIM),
    ("Brushing", "also called napping", g(42, 270, 1, loopback()) + g(180, 392, 1, wire), "Fine wires pull fibres out of the loops.", BROWN),
    ("Fleece", "also called brushed back", g(42, 300, 1, loopback(brushed=True)), "Same smooth front. The back is now soft, thick and warm.", RED)]):
    x = 40 + k*380; cx = x + 180
    b += card(x, 132, 352, 460, top=c) + step(x+38, 178, k+1, "", c, 22) + label(cx+10, 184, n, 28, 800, c) + label(cx+10, 214, sub, 19, 600, MUTED)
    b += g(x-4, 0, 1, pic) + wrap_label(cx-4, 500, l, 310, 21, 600)
b += src("Source: Cotton Incorporated (simplified)")
save(D+"12-french-terry-to-fleece.svg", canvas("How fleece gets its soft back", b))

# 4. Table
b = title("Which knit is which?", "A quick guide for checking a fabric sample")
b += table(("Fabric", "Front and back", "Stretch", "Cut edges", "Typical uses"), [
    ("Single jersey", "Different on each side", "More in width than length", "Curl", "T-shirts, underwear"),
    ("Rib", "Same: ridges on both sides", "Very stretchy in width", "Do not curl", "Cuffs, collars, waistbands"),
    ("Interlock", "Same: smooth on both sides", "Firmer than rib", "Do not curl", "Baby clothes, dresses"),
    ("Fleece", "Smooth front, brushed back", "Moderate", "Can curl", "Hoodies, winter sportswear")], (170, 290, 240, 150, 270), 135, 100, 20)
b += src("Sources: Cotton Incorporated; University of Kentucky")
save(D+"12-knit-fabric-table.svg", canvas("Common knit fabrics compared", b))
print("done")
