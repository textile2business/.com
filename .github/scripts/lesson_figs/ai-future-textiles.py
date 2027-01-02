# All figures for the course "The Thinking Thread: AI and the Future of Textiles" (ai-future-textiles).
# Run from repo root: python3 .github/scripts/lesson_figs/ai-future-textiles.py   (then svg_to_jpg.sh for each NN-hero.svg)
# Facts: see the Sources list at the end of each lesson. Reality Meter scores are our own judgement (January 2027).
import sys; sys.path.insert(0, ".github/scripts")
from lesson_figures import *
D = "assets/learn/ai-future-textiles/"
def out(name, caption, body, source=""):
    save(D+name+".svg", canvas(caption, body + (label(1150, 650, "Source: "+source, 14, 600, MUTED, "end") if source else "")))
def H(n, big, art): out(f"{n:02d}-hero", "The Thinking Thread", hero(n, big, art))
def M(n, level, heading, good, missing): out(f"{n:02d}-meter", "Reality Meter", meter(level, heading, good, missing))
W = "#f7f4ec"

# ---- opening pictures ----
H(1, ["Meet", "Shirt Zero"], g(0, 10, 2.1, tshirt(W)) + g(0, 30, .75, chip(SKY)) )
H(2, ["Can AI", "invent a", "fibre?"], spider_web("#8fb4dd", 205) + g(20, 10, 1.3, spider("#fff")) + g(120, 120, .7, chip(GREEN)))
H(3, ["Who told", "the farmer", "to wait?"], g(-80, 40, 1.5, cotton()) + g(95, 10, 1.5, phone(g(0, -10, .5, moth()) + f'<rect x="-36" y="-40" width="72" height="50" fill="none" stroke="{RED}" stroke-width="4"/>' + label(0, 46, "WAIT", 20, 800, GREEN), "#04101f")))
sk = f'<path d="M-50,30 L-10,-30 L30,20 M-10,-30 V60" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
def motif(c=RED, k=9):
    pat = ["....x....", "...xxx...", ".x..x..x.", "xxx.x.xxx", ".x.xxx.x.", "...xxx...", ".xx.x.xx.", "x...x...x", "....x...."]
    return "".join(f'<rect x="{(i-4.5)*16}" y="{(j-4.5)*16}" width="15" height="15" fill="{c}"/>' for j, r in enumerate(pat) for i, ch in enumerate(r) if ch == "x")
H(4, ["Can AI", "draw a", "Jamdani?"], f'<g transform="rotate(-8)"><rect x="-205" y="-120" width="160" height="200" fill="#fff"/>{g(-125, -25, 1.1, sk)}</g>' + f'<rect x="30" y="-110" width="185" height="210" fill="{W}"/>' + g(122, -5, 1.15, motif()) + f'<path d="M-40,130 Q20,175 85,125" stroke="{GOLD}" stroke-width="8" fill="none"/><path d="M98,112 l-30,2 l18,24z" fill="{GOLD}"/>')
H(5, ["The colour", "that lies"], f'<g transform="rotate(-6)"><rect x="-180" y="-120" width="180" height="240" fill="#123e77"/><rect x="0" y="-120" width="180" height="240" fill="#5d93cf"/>' + label(-90, 15, "WET", 42, 800, "#fff") + label(90, 15, "DRY", 42, 800, "#fff") + '</g>' + g(-120, -130, .8, drop()) + g(140, 130, .7, sun()))
H(6, ["The machine", "that never", "blinks"], g(0, 60, 1.6, f'<g transform="translate(-75,-75)">{""}</g>' + g(0, 0, 1, f'<rect x="-100" y="-60" width="200" height="120" fill="#5d93cf"/>' + "".join(f'<line x1="{x}" y1="-60" x2="{x}" y2="60" stroke="#82afe0" stroke-width="5"/>' for x in range(-90, 100, 20)) + f'<line x1="40" y1="-60" x2="40" y2="60" stroke="{RED}" stroke-width="7"/><rect x="18" y="-44" width="44" height="88" fill="none" stroke="#fff" stroke-width="5"/>')) + g(0, -130, 1.25, camera("#04101f")))
H(7, ["Why can't", "robots sew", "a shirt?"], g(-45, 30, 1.9, robot_arm()) + g(90, 126, 1.35, handkerchief()))
H(8, ["The shirt", "that feels", "you move"], g(0, 5, 2.1, tshirt(DENIM)) + "".join(f'<path d="{p}" stroke="{GOLD}" stroke-width="7" fill="none" stroke-dasharray="16 8"/>' for p in ("M-55,-90 C-60,0 -50,60 -55,150", "M55,-90 C60,0 50,60 55,150")) + "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{SKY}" stroke="#fff" stroke-width="4"/>' for x, y in ((-57, -20), (57, -20), (-54, 80), (54, 80))) )
H(9, ["The shirt", "that nobody", "bought"], "".join(g(x, y, .78, tshirt(c)) for x, y, c in ((-130, -80, GREY), (0, -80, GREY), (130, -80, GREY), (-130, 75, GREY), (0, 75, GREEN), (130, 75, GREY))))
H(10, ["Can light", "read your", "old shirt?"], f'<path d="M0,-150 L-120,110 H120z" fill="{GOLD}" opacity=".35"/>' + g(0, -165, .9, camera("#04101f")) + g(0, 60, 1.25, tshirt("#c7a9a0")) + g(150, 130, .9, recycle("#45b98a")))
H(11, ["The hands", "behind", "the thread"], g(-85, 10, 1.35, worker(GREEN)) + g(100, 10, 1.3, robot_arm()) + label(0, 165, "Rahima, line supervisor", 25, 800, "#fff"))
H(12, ["Build your", "own", "Shirt Zero"], g(0, 0, 1.9, f'<rect x="-75" y="-95" width="150" height="190" rx="8" fill="{W}"/>' + g(0, -15, .62, tshirt(DENIM)) + label(0, 72, "2035", 24, 800)))

# ---- lesson 1 ----
out("01-meter", "Reality Meter", meter(0, "How close is an idea to daily life?", "", ""))
b = title("Twelve clues, one shirt", "The road we follow in this course")
stops = [("Shirt Zero", GOLD), ("Fibre", GREEN), ("Field", GREEN), ("Design", DENIM), ("Colour", DENIM), ("Checking", DENIM), ("Sewing", DENIM), ("Sensing", SKY), ("Selling", SKY), ("Second life", SKY), ("People", RED), ("Your plan", GOLD)]
pos = [(120+k*192, 220) for k in range(6)] + [(1080-k*192, 440) for k in range(6)]
b += f'<path d="M120,220 H1080 C1170,220 1170,440 1080,440 H120" fill="none" stroke="{TAN}" stroke-width="16"/>'
for k, ((t, c), (x, y)) in enumerate(zip(stops, pos)): b += f'<circle cx="{x}" cy="{y}" r="44" fill="{c}" stroke="#fff" stroke-width="6"/>' + label(x, y+13, k+1, 36, 800, "#fff" if c != GOLD else INK) + label(x, y+84, t, 24, 800)
out("01-journey", "Course map", b)

b = title("The four jobs of AI in textiles", "From the easiest to the hardest")
b += icon_cards([("See", "Look and name it: a hole in the fabric, a moth in a trap", camera(), GREEN), ("Predict", "Estimate what comes next: the dry colour, next month's sales", magnifier(), SKY),
                 ("Create", "Make something new: a motif, a protein", bulb(), GOLD), ("Act", "Move real things: a robot arm picks up a sleeve", robot_arm(), RED)], y=145, h=390, arrows=True, size=21, head=30)
out("01-four-jobs", "Four jobs of AI", b)

# ---- lesson 2 ----
b = title("From a design to a T-shirt", "What the AI did, and what is still to do")
b += icon_cards([("1. Design", "Write a new protein on a screen", chip(GREEN), GREEN), ("2. Make it", "Grow the real protein in a lab", beaker(SKY), GREY), ("3. Spin it", "Turn liquid into a solid fibre", bobbin(GOLD), GREY),
                 ("4. Test it", "Strength, washing, comfort", magnifier(), GREY), ("5. Scale up", "Tonnes at a fair price", factory(MUTED), GREY)], y=140, h=340, arrows=True, size=19, head=24)
b += f'<rect x="40" y="505" width="189" height="52" rx="26" fill="{GREEN}"/>' + label(134, 539, "AI did this", 23, 800, "#fff") + f'<rect x="273" y="505" width="887" height="52" rx="26" fill="{GREY}"/>' + label(716, 539, "Not reported in the studies we read", 23, 800, "#fff")
out("02-gap", "Design to fibre", b)
M(2, 1, "Spider silk written by AI", "A model trained on about 1,000 silk sequences can write new ones that pass computer checks.", "We found no report of the new silk being made, spun and tested as a fibre.")

# ---- lesson 3 ----
b = title("Cotton yield with and without the app", "One district in Karnataka, India, summer 2020")
b += bars([("With the app", "38 farmers", 15.3, "15.3 quintals per acre", GREEN), ("Without the app", "about 42 farmers", 13.1, "13.1 quintals per acre", GREY)], y=150, rh=86, x0=290, full=520)
b += card(40, 350, 549, 220, top=GOLD) + label(66, 398, "Caution 1: small groups", 24, 800, BROWN, "start") + wrap_label(66, 436, "Around 40 farmers on each side, in one place. They also sprayed about three times, and the others twice.", 500, 21, 600, INK, "start", 1.4)
b += card(611, 350, 549, 220, top=RED) + label(637, 398, "Caution 2: another season", 24, 800, RED, "start") + wrap_label(637, 436, "Across several states in 2021 to 2022 there was no significant benefit. Heavy rain had kept pests away.", 500, 21, 600, INK, "start", 1.4)
out("03-results", "Cotton trial", b, "Ghate and Kulkarni, 2024")
M(3, 3, "AI pest advice for cotton farmers", "The app works on ordinary phones and real farmers use it. One small comparison showed about 16% more cotton.", "Large, independent trials over several seasons and kinds of weather.")

# ---- lesson 4 ----
b = title("From a photo to knitting instructions", "MIT, Neural Inverse Knitting, 2019")
b += card(50, 145, 290, 290) + g(195, 275, 1.25, g(-75, -75, 1, "") + knit(DENIM)) + label(195, 412, "Photo of a fabric", 22, 800)
b += arrow(355, 290, 440, 290) + g(520, 285, 1.0, chip(GREEN)) + label(520, 412, "AI model", 22, 800) + arrow(605, 290, 690, 290)
import random; rnd = random.Random(4)
b += card(705, 145, 445, 290) + "".join(f'<rect x="{738+i*38}" y="{165+j*35}" width="35" height="32" fill="{(DENIM if rnd.random() < .68 else rnd.choice([GOLD, RED, GREEN, SKY]))}"/>' for i in range(10) for j in range(6)) + label(927, 412, "Grid of 17 kinds of instruction", 22, 800)
for x, n, t, c in ((50, "94%", "right, counting every stitch", GREEN), (611, "80%", "right, on the patterned stitches only", RED)):
    b += card(x, 460, 539, 118, top=c) + label(x+30, 542, n, 58, 800, c, "start") + wrap_label(x+190, 518, t, 330, 23, 700, INK, "start")
out("04-inverse", "Photo to machine code", b, "Kaspar and others, 2019")
M(4, 2, "AI that designs fabric a machine can make", "Models can finish a Jamdani motif from a sketch and read many stitches from a photo.", "Reliable instructions for rare stitches, without correction by an expert. Fair rules for using traditional motifs.")

# ---- lesson 5 ----
b = title("How wrong was each method?", "Colour error when predicting dry cloth from wet cloth, in Delta E. Smaller is better.")
x0, full, top = 420, 620, 13.8
b += bars([("Neural network", "typical error", .7, "", GREEN), ("Other AI models", "1.1 to 1.6", 1.6, "1.1 to 1.6", SKY), ("Without AI", "worst case", 13.8, "up to 13.8", RED)], y=165, rh=104, x0=x0, full=full)
lx = x0+full/top; b += f'<line x1="{lx:.0f}" y1="150" x2="{lx:.0f}" y2="480" stroke="{INK}" stroke-width="4" stroke-dasharray="10 7"/>' + label(round(lx), 512, "Usual limit, about 1", 22, 800)
b += label(round(lx)+14, 199, "0.7", 23, 800, INK, "start")
b += label(600, 568, "763 fabric samples, measured wet and dry", 21, 700, MUTED)
out("05-deltae", "Colour error", b, "NC State University, 2025")
M(5, 2, "AI prediction of the final shade", "A neural network predicted the dry colour with a typical error of 0.7, inside the usual limit.", "Reports of it guiding a busy dye house every day, with many colours, fabrics and machines.")

# ---- lesson 6 ----
b = title("Where one AI inspection system works", "90 reported sites in ten countries")
rows = [("Portugal", 22), ("Bangladesh", 20), ("Türkiye", 18), ("Uzbekistan", 8), ("Indonesia", 6), ("India", 6), ("Italy", 5), ("Three others", 5)]
b += bars([(t, "", v, str(v), GREEN if t == "Bangladesh" else "#a9bdd6") for t, v in rows], y=132, rh=57, x0=300, full=760)
out("06-sites", "AI inspection sites", b, "Apparel Impact Institute, Smartex page")
M(6, 4, "AI cameras that check fabric", "Factories buy and run it. One system lists 90 sites, with 20 of them in Bangladesh.", "More independent tests. Many figures come from suppliers and their customers, and unusual fabrics are still hard.")

# ---- lesson 7 ----
b = title("Three ways around the softness of cloth", "Change the problem instead of copying the human hand")
b += icon_cards([("Make it stiff", "Treat the cloth so it behaves like card, then wash it out. 90% success in a 2026 denim trial.", g(0, 0, .95, f'<rect x="-70" y="-55" width="140" height="110" rx="4" fill="{DENIM}"/><rect x="-58" y="-43" width="116" height="86" fill="none" stroke="{GOLD}" stroke-width="4" stroke-dasharray="9 6"/>'), DENIM),
                 ("Forget the needle", "Join the pieces with tiny dots of glue. A stitch-free T-shirt went on sale in December 2026.", g(0, 0, 1, f'<rect x="-80" y="-45" width="100" height="90" fill="{SKY}"/><rect x="-20" y="-45" width="100" height="90" fill="{GREEN}" opacity=".85"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/>' for x in (-10, 0, 10) for y in range(-36, 40, 12))), SKY),
                 ("Make one simple thing", "Build a machine only for basic T-shirts. Pilot factories are starting now.", g(0, -14, .85, tshirt(GOLD)), GOLD)], y=140, h=400, size=22, head=28)
out("07-three-ways", "Robots and cloth", b)
M(7, 3, "Robots that make whole garments", "Trials on denim shorts reached 90% success, and a few stitch-free T-shirts are on sale.", "High speed, low cost and many styles, shown by independent tests and not only by company claims.")

# ---- lesson 8 ----
b = title("One fibre guesses, four fibres agree", "How often the clothes recognised the right exercise")
for x, pc, t, n, c in ((60, 70, "One fibre alone", 1, SKY), (620, 95, "Four fibres together", 4, GREEN)):
    b += card(x, 140, 520, 420, top=c) + label(x+260, 195, t, 28, 800)
    for k in range(4): b += f'<path d="M{x+125+k*90},225 q24,22 0,44 t0,44" stroke="{c if k < n else "#ddd6c5"}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    b += label(x+260, 430, ("about " if pc == 70 else "nearly ")+f"{pc}%", 66, 800, c) + f'<rect x="{x+50}" y="465" width="420" height="30" rx="15" fill="#e6e0d0"/><rect x="{x+50}" y="465" width="{420*pc/100:.0f}" height="30" rx="15" fill="{c}"/>' + label(x+260, 535, "Squats, planks, lunges, arm circles", 20, 600, MUTED)
out("08-together", "Fibre computers", b, "MIT News, 2025")
M(8, 2, "Clothes with a computer inside the fibre", "A stretchy, washable fibre with sensors and a processor recognised four exercises well.", "Results from daily life, a fair price, strong privacy, and a way to recycle fibres that contain batteries.")

# ---- lesson 9 ----
b = title("100 clothes bought online in the EU", "About 20 come back, and about 14 of those because of fit or style")
for k in range(100):
    c = RED if k < 14 else GOLD if k < 20 else "#a9bdd6"
    b += g(90+(k % 20)*53.6, 185+(k//20)*64, .27, tshirt(c))
for x, c, t in ((90, RED, "14 returned for fit or style"), (475, GOLD, "6 returned for other reasons"), (860, "#a9bdd6", "80 kept")): b += f'<rect x="{x}" y="522" width="34" height="34" rx="6" fill="{c}"/>' + label(x+48, 547, t, 22, 700, INK, "start")
out("09-returns", "Online returns", b, "European Environment Agency, rounded")
M(9, 4, "AI that forecasts fashion demand", "Retailers can buy and use these tools today, and research shows how to forecast products with no history.", "Independent proof of how many unsold clothes they really prevent.")

# ---- lesson 10 ----
b = title("An enzyme with a digital teacher", "How AI helped to design FAST-PETase, 2022")
b += icon_cards([("AI suggests", "Three of the five final changes came from a model", chip(GREEN), GREEN), ("The lab tests", "Scientists made the enzyme and it worked", beaker(SKY), SKY),
                 ("Packaging", "51 used containers almost fully broken down in about a week", recycle(DENIM), DENIM), ("Clothing?", "Harder: ordered fibres, dyes, blends, zips and buttons", g(0, -14, .85, tshirt(RED)), RED)], y=145, h=400, arrows=True, size=20, head=26)
out("10-enzyme", "AI-designed enzyme", b, "Nature, 2022")
b = title("The Reality Meter", "Two ideas for old clothes")
for r, (t, lv, txt) in enumerate((("Automatic sorting with light and AI", 3, "Large plants were built, but one of the best known was put up for sale because the market grew slowly."), ("Enzyme recycling of clothing", 2, "Proven on packaging. Textiles need extra steps, and the first big plant is expected in 2028."))):
    y = 135+r*228; b += card(40, y, 1120, 212) + label(66, y+42, t, 26, 800, INK, "start")
    for k in range(5):
        on = k < lv; f = ("#fff" if k != 2 else INK) if on else MUTED
        b += f'<rect x="{66+k*216}" y="{y+60}" width="206" height="72" rx="10" fill="{METER_COL[k] if on else "#e6e0d0"}"' + (f' stroke="{INK}" stroke-width="5"' if k+1 == lv else "") + '/>' + label(66+k*216+103, y+104, f"{k+1}  {METER[k][0]}", 20, 800, f)
    b += wrap_label(66, y+164, txt, 1075, 20, 600, INK, "start")
out("10-meter", "Reality Meter", b)

# ---- lesson 11 ----
b = title("What garment workers said about automation", "Survey of 429 workers around Dhaka, August to October 2024")
for k, (n, t, c) in enumerate((("85%", "of workers who moved to automated machines felt less physical strain", GREEN), ("62%", "of workers said women were replaced, moved or lost their jobs", RED), ("41%", "said they received no formal training", GOLD))):
    x = 40+k*380; b += card(x, 150, 360, 390, top=c) + label(x+180, 275, n, 92, 800, c if c != GOLD else BROWN) + wrap_label(x+180, 335, t, 310, 25, 700, INK, "middle", 1.4)
out("11-survey", "Worker survey", b, "BRAC University study, via FashionUnited")
b = title("The fair AI test", "Five questions to ask before you sign")
b += icon_cards([("1. Danger", "Does it remove danger and strain, or only people?", flame(), RED), ("2. Training", "Who is trained first? Are women on the list?", worker(GREEN), GREEN), ("3. Gain", "If output rises, does pay rise too?", coin(), GOLD),
                 ("4. Voice", "Can a worker say that the machine is wrong?", speech("No!", 130, 80, "#cfe3f3"), SKY), ("5. Watching", "Cloth, machine or human: what does it watch?", camera(), DENIM)], y=145, h=390, size=21, head=26)
out("11-fair-test", "Fair AI test", b)

# ---- lesson 12 ----
b = title("Could we make Shirt Zero today?", "Our Reality Meter scores, January 2027")
rows = [("Fabric inspection", 4), ("Demand forecasting", 4), ("Pest advice in the field", 3), ("Robots making garments", 3), ("Sorting old clothes", 3), ("Predicting the dyed colour", 2), ("Machine-ready design", 2), ("Computers in the fibre", 2), ("A fibre invented by AI", 1)]
for k, (t, v) in enumerate(rows):
    y = 128+k*51; b += label(440, y+29, t, 23, 800, INK, "end")
    for j in range(5): b += f'<rect x="{465+j*122}" y="{y}" width="114" height="41" rx="8" fill="{METER_COL[v-1] if j < v else "#e6e0d0"}"/>'
    b += label(1095, y+30, v, 27, 800, INK, "start")
for j, (t, _) in enumerate(METER): b += label(465+j*122+57, 606, t, 16, 700, MUTED)
out("12-scoreboard", "Scoreboard", b)
b = title("Your 90-day AI plan", "One problem, one number, one person")
b += icon_cards([("Days 1 to 30: watch", "Choose one costly problem. Measure it every day. Buy nothing.", magnifier(), SKY), ("Days 31 to 60: try", "One small tool on one machine. Keep a normal machine beside it.", chip(GOLD), GOLD),
                 ("Days 61 to 90: decide", "Compare the numbers and the full cost. Stop, change or grow.", paper(), GREEN)], y=145, h=390, arrows=True, size=23, head=27)
out("12-plan", "90-day plan", b)
