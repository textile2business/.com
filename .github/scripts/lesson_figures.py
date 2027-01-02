"""T2B lesson figure kit: draws simple teaching diagrams (SVG) for Learn Textile lessons.

Use from another script:
    import sys; sys.path.insert(0, ".github/scripts")
    from lesson_figures import *
    svg = canvas("Fibre to garment", body)   # body = SVG shapes for a 1200x675 canvas
    save("assets/learn/textile-basics/01-flow.svg", svg)

All pictures are our own drawings (no photos from other websites).
Building blocks below: step(), arrow(), label(), and icons cotton(), cone(), woven(), knit(),
nonwoven(), tshirt(), shirt(), factory(), ship(), sheep(), cocoon(), flax(), drop(), beaker(),
needle(), scissors(), box(), magnifier(), tag(), roll(), map_pin(), tree(), barrel(), spinneret(),
bale(), gin(), seed(), bottle(), cow(), fibre(), jute(), hank(), stem_section(), chips(), rollers(), pulp(), bath(),
card_drum(), sliver_can(), bobbin(), twisted(), ply(), strand(), yarn_type(),
beam(), harness(), reed(), shuttle(), plain_weave(),
weave(), float_line(), weft_loops(), warp_loops(), latch_needle(), stitches(), fuzz(), needle_yarn(), loopback(), balance(), range_bars(), jeans(), indigo_yarn(), flame(), cloth(), ribbon_fibre(), tuft(), check_cloth(), heather(), dye_tank(), flower(), print_cloth(), flat_screen(), rotary_screen(), inkjet_head(), heat_press(), woven_side(), pile_side(), crease_cloth(), web_side(), fibre_web(), face_mask(), seat_belt(), road_layers(), car(), tent(), air_filter(), stadium().
Layouts: wrap_label(), icon_cards(), table(), bars(). More icons: worker(), sun(), bulb(), coin(), recycle(), paper(), chip(), camera(), phone(), moth(), spider_web(), spider(), robot_arm(), handkerchief(), speech().
AI course layouts: meter() for the Reality Meter, hero() for dark opening pictures.
Add new icons here when needed.
"""
import math, os
DENIM="#1f4e8c"; SKY="#1ea0e6"; GREEN="#0a7a4a"; CREAM="#fdfcf9"; PAPER="#f4f0e6"; INK="#1b1d22"
RED="#b23a2e"; GOLD="#c9a227"; TAN="#d9c9a3"; BROWN="#8a5a3b"; GREY="#9aa1ad"; MUTED="#5d6270"
FONT='font-family="Inter, Segoe UI, Roboto, Arial, sans-serif"'

def canvas(caption, body, w=1200, h=675):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(caption)}">'
            f'<defs><pattern id="g" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#e8e1cf" stroke-width="1"/></pattern>'
            f'<marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="{INK}"/></marker></defs>'
            f'<rect width="{w}" height="{h}" fill="{PAPER}"/><rect width="{w}" height="{h}" fill="url(#g)"/>'
            f'{body}{pill(caption, h)}</svg>')

def esc(t): return str(t).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace('"',"&quot;")
def pill(t, h=675):
    w = 40 + 9.6*len("T2B illustration · "+t)
    return (f'<rect x="24" y="{h-51}" width="{w:.0f}" height="34" rx="17" fill="{INK}" opacity=".78"/>'
            f'<text x="42" y="{h-28}" {FONT} font-size="17" font-weight="700" fill="#fff">T2B illustration · {esc(t)}</text>')
def label(x, y, t, size=24, weight=700, fill=INK, anchor="middle"):
    return f'<text x="{x}" y="{y}" {FONT} font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{esc(t)}</text>'
def title(t, sub=""):
    s = label(600, 70, t, 38, 800)
    return s + (label(600, 108, sub, 21, 500, MUTED) if sub else "")
def arrow(x1, y1, x2, y2, w=5, col=INK):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" marker-end="url(#ah)"/>'
def card(x, y, w, h, fill="#fff", stroke="#e4e0d6", top=None):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
    if top: s += f'<rect x="{x}" y="{y}" width="{w}" height="8" rx="4" fill="{top}"/>'
    return s
def step(x, y, n, t, col=DENIM, r=26):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>' + label(x, y+8, n, 24, 800, "#fff"))
def g(x, y, s, inner): return f'<g transform="translate({x},{y}) scale({s})">{inner}</g>'

# ---- icons, drawn around (0,0), about 160px tall at scale 1 ----
def cotton():
    stem = f'<path d="M0,80 V30" stroke="{BROWN}" stroke-width="10" stroke-linecap="round"/>'
    bracts = (f'<path d="M0,40 C-30,40 -60,20 -70,0 C-40,0 -15,15 0,40z" fill="#5e7d4a"/>'
              f'<path d="M0,40 C30,40 60,20 70,0 C40,0 15,15 0,40z" fill="#5e7d4a"/>')
    boll = (f'<circle cx="-34" cy="-6" r="40" fill="#fff" stroke="#e1d9c6" stroke-width="3"/><circle cx="34" cy="-6" r="40" fill="#fff" stroke="#e1d9c6" stroke-width="3"/>'
            f'<circle cx="0" cy="-40" r="42" fill="#fff" stroke="#e1d9c6" stroke-width="3"/>')
    return stem + boll + bracts
def cone(col=DENIM):
    stripes = "".join(f'<line x1="-46" y1="{y}" x2="46" y2="{y-10}" stroke="rgba(255,255,255,.35)" stroke-width="4"/>' for y in range(-50, 70, 18))
    return (f'<path d="M-30,-70 H30 L50,70 H-50z" fill="{col}"/>{stripes}<rect x="-12" y="-82" width="24" height="16" fill="{TAN}"/>'
            f'<ellipse cx="0" cy="72" rx="62" ry="14" fill="{TAN}"/>')
def woven(c1=DENIM, c2=SKY, n=6, size=150):
    s = size/n; o = -size/2; out = f'<rect x="{o}" y="{o}" width="{size}" height="{size}" fill="{c2}"/>'
    for i in range(n):
        for j in range(n):
            if (i+j) % 2 == 0: out += f'<rect x="{o+i*s+2}" y="{o+j*s+2}" width="{s-4}" height="{s-4}" rx="3" fill="{c1}"/>'
            else: out += f'<rect x="{o+i*s+2}" y="{o+j*s+2}" width="{s-4}" height="{s-4}" rx="3" fill="{c2}" stroke="rgba(0,0,0,.08)"/>'
    return out
def knit(col=GREEN, rows=5, cols=5, size=150):
    o = -size/2; sx = size/cols; sy = size/rows; out = f'<rect x="{o}" y="{o}" width="{size}" height="{size}" fill="#cfe7da"/>'
    for r in range(rows):
        for c in range(cols):
            x = o + c*sx + sx/2; y = o + r*sy + sy/2
            out += f'<path d="M{x-sx*0.38},{y-sy*0.4} Q{x},{y+sy*0.6} {x+sx*0.38},{y-sy*0.4}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
    return out
def nonwoven(col=GOLD, size=150, seed=7):
    o = -size/2; out = f'<rect x="{o}" y="{o}" width="{size}" height="{size}" fill="#f1e6c4"/>'; r = seed
    for k in range(34):
        r = (r*9301 + 49297) % 233280; a = r/233280*math.pi
        r = (r*9301 + 49297) % 233280; x = o + 10 + r/233280*(size-20)
        r = (r*9301 + 49297) % 233280; y = o + 10 + r/233280*(size-20)
        out += f'<line x1="{x-28*math.cos(a):.0f}" y1="{y-28*math.sin(a):.0f}" x2="{x+28*math.cos(a):.0f}" y2="{y+28*math.sin(a):.0f}" stroke="{col if k%2 else BROWN}" stroke-width="4" stroke-linecap="round"/>'
    return out
def tshirt(col=DENIM):
    return (f'<path d="M-40,-70 l-60,30 l22,48 l28,-12 v104 h100 v-104 l28,12 l22,-48 l-60,-30 q-30,26 -60,0z" fill="{col}"/>'
            f'<path d="M-40,-70 q30,26 60,0" fill="none" stroke="rgba(0,0,0,.25)" stroke-width="5"/>')
def shirt(col="#fff"):
    return (tshirt(col).replace('l28,-12 v104 h100 v-104 l28,12', 'l28,-12 v104 h100 v-104 l28,12')
            + f'<line x1="-10" y1="-58" x2="-10" y2="100" stroke="{GREY}" stroke-width="3"/>'
            + "".join(f'<circle cx="-2" cy="{y}" r="4" fill="{GREY}"/>' for y in (-30, 0, 30, 60)))
def factory(col=DENIM):
    return (f'<path d="M-90,70 V-10 L-50,-40 V-10 L-10,-40 V-10 L30,-40 V-10 L70,-40 V70z" fill="{col}"/>'
            f'<rect x="50" y="-90" width="22" height="60" fill="{INK}"/>'
            + "".join(f'<rect x="{x}" y="10" width="26" height="22" fill="{GOLD}"/>' for x in (-72, -30, 12)) +
            f'<rect x="-14" y="40" width="28" height="30" fill="{INK}"/>')
def ship(col=RED):
    boxes = "".join(f'<rect x="{x}" y="-40" width="34" height="30" fill="{c}"/>' for x, c in zip(range(-70, 70, 38), [DENIM, GOLD, GREEN, SKY]))
    return (f'{boxes}<path d="M-100,-10 H100 L80,40 H-80z" fill="{col}"/><rect x="60" y="-70" width="24" height="60" fill="#fff"/>'
            f'<path d="M-120,55 q20,-12 40,0 t40,0 t40,0 t40,0 t40,0 t40,0" fill="none" stroke="{SKY}" stroke-width="6"/>')
def sheep():
    wool = "".join(f'<circle cx="{x}" cy="{y}" r="30" fill="#fff" stroke="#e1d9c6" stroke-width="2"/>' for x, y in [(-50,-10),(-15,-30),(25,-25),(55,0),(20,15),(-25,15)])
    return (f'<rect x="-45" y="20" width="12" height="50" fill="{INK}"/><rect x="25" y="20" width="12" height="50" fill="{INK}"/>{wool}'
            f'<ellipse cx="85" cy="-20" rx="24" ry="30" fill="{INK}"/>')
def cocoon(): return f'<ellipse cx="0" cy="0" rx="70" ry="44" fill="#fff6dc" stroke="{TAN}" stroke-width="4"/>' + "".join(f'<path d="M{x},-38 q12,38 0,76" fill="none" stroke="{TAN}" stroke-width="2"/>' for x in range(-50, 60, 20))
def flax(): return "".join(f'<path d="M{x},80 Q{x+10},0 {x+4},-70" stroke="{GREEN}" stroke-width="6" fill="none"/><circle cx="{x+4}" cy="-78" r="12" fill="#6fa8dc"/>' for x in (-40, -10, 20, 50))
def drop(col=SKY): return f'<path d="M0,-70 C40,-10 55,20 55,40 A55,55 0 0 1 -55,40 C-55,20 -40,-10 0,-70z" fill="{col}"/>'
def beaker(col=RED): return f'<path d="M-35,-70 V-10 L-70,60 H70 L35,-10 V-70z" fill="#fff" stroke="{INK}" stroke-width="5"/><path d="M-55,30 L-70,60 H70 L55,30z" fill="{col}"/>'
def needle(): return f'<line x1="-70" y1="60" x2="70" y2="-60" stroke="{GREY}" stroke-width="8" stroke-linecap="round"/><ellipse cx="58" cy="-50" rx="8" ry="4" fill="{PAPER}" transform="rotate(-40 58 -50)"/><path d="M58,-50 C10,-80 -40,-20 -80,-40" stroke="{RED}" stroke-width="4" fill="none"/>'
def scissors(): return f'<circle cx="-40" cy="50" r="24" fill="none" stroke="{RED}" stroke-width="10"/><circle cx="40" cy="50" r="24" fill="none" stroke="{RED}" stroke-width="10"/><line x1="-25" y1="32" x2="45" y2="-70" stroke="{GREY}" stroke-width="12"/><line x1="25" y1="32" x2="-45" y2="-70" stroke="{GREY}" stroke-width="12"/>'
def box(): return f'<rect x="-70" y="-50" width="140" height="110" rx="6" fill="#c9a77a" stroke="#8a6a44" stroke-width="4"/><rect x="-12" y="-50" width="24" height="110" fill="#e8d9b8"/>'
def magnifier(): return f'<circle cx="-15" cy="-15" r="50" fill="#e6f3fb" stroke="{INK}" stroke-width="10"/><line x1="22" y1="22" x2="70" y2="70" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>'
def tag(t="100% COTTON"): return f'<path d="M-80,-40 H50 L80,0 L50,40 H-80z" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="52" cy="0" r="7" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>' + label(-15, 8, t, 20, 800)
def roll(col=DENIM): return f'<rect x="-80" y="-45" width="140" height="90" fill="{col}"/><ellipse cx="60" cy="0" rx="22" ry="45" fill="{col}" stroke="rgba(0,0,0,.25)" stroke-width="3"/><ellipse cx="60" cy="0" rx="7" ry="14" fill="{PAPER}"/><path d="M-80,-45 L-120,60 H40 L60,45" fill="{col}" opacity=".85"/>'
def map_pin(col=RED): return f'<path d="M0,40 C-30,0 -36,-14 -36,-30 A36,36 0 0 1 36,-30 C36,-14 30,0 0,40z" fill="{col}"/><circle cx="0" cy="-30" r="12" fill="#fff"/>'
def tree(): return f'<rect x="-12" y="10" width="24" height="70" fill="{BROWN}"/><circle cx="0" cy="-30" r="55" fill="{GREEN}"/><circle cx="-38" cy="5" r="34" fill="{GREEN}"/><circle cx="38" cy="5" r="34" fill="{GREEN}"/>'
def barrel(col=INK): return f'<rect x="-50" y="-70" width="100" height="140" rx="10" fill="{col}"/>' + "".join(f'<rect x="-54" y="{y}" width="108" height="10" rx="4" fill="{GREY}"/>' for y in (-45, 0, 45)) + f'<path d="M0,-25 C18,0 22,10 22,18 A22,22 0 0 1 -22,18 C-22,10 -18,0 0,-25z" fill="{GOLD}"/>'
def spinneret(col=SKY):
    holes = "".join(f'<circle cx="{x}" cy="0" r="5" fill="{INK}"/>' for x in range(-40, 41, 20))
    lines = "".join(f'<line x1="{x}" y1="8" x2="{x*0.6:.0f}" y2="85" stroke="{col}" stroke-width="3"/>' for x in range(-40, 41, 20))
    return f'<path d="M-55,-70 H55 V-20 L65,-8 H-65 L-55,-20z" fill="{GREY}"/><rect x="-65" y="-8" width="130" height="16" fill="#cfd3da"/>{holes}{lines}'

def bale():
    straps = "".join(f'<rect x="{x}" y="-58" width="8" height="116" fill="{BROWN}"/>' for x in (-50, -14, 22))
    return (f'<rect x="-80" y="-55" width="160" height="110" rx="10" fill="#f6f1e4" stroke="{TAN}" stroke-width="4"/>{straps}'
            + "".join(f'<path d="M{x},{y} q8,-6 16,0" stroke="#e1d9c6" stroke-width="3" fill="none"/>' for x, y in [(-70,-30),(-30,10),(40,-25),(50,30),(-65,35)]))
def gin(col=DENIM):
    saws = "".join(f'<circle cx="{x}" cy="5" r="18" fill="{GREY}" stroke="{INK}" stroke-width="3"/>' for x in (-40, 0, 40))
    return (f'<rect x="-80" y="-60" width="160" height="120" rx="12" fill="{col}"/><path d="M-30,-60 L-10,-90 H10 L30,-60z" fill="{col}"/>'
            f'<rect x="-64" y="-20" width="128" height="50" rx="8" fill="#e8edf5"/>{saws}'
            f'<rect x="-60" y="40" width="120" height="10" rx="4" fill="{GOLD}"/>')
def seed(col=BROWN): return f'<ellipse cx="0" cy="0" rx="22" ry="34" fill="{col}"/><ellipse cx="-6" cy="-10" rx="6" ry="12" fill="rgba(255,255,255,.25)"/>'
def bottle(col=GOLD):
    return (f'<rect x="-14" y="-80" width="28" height="22" rx="4" fill="{INK}"/><path d="M-14,-58 H14 L34,-24 V70 H-34 V-24z" fill="{col}"/>'
            f'<rect x="-26" y="0" width="52" height="40" rx="4" fill="#fff"/>' + label(0, 27, "OIL", 18, 800))
def cow():
    return (f'<ellipse cx="0" cy="0" rx="80" ry="44" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="-10" r="16" fill="{INK}"/><circle cx="30" cy="12" r="12" fill="{INK}"/>'
            + "".join(f'<rect x="{x}" y="36" width="14" height="40" fill="{INK}"/>' for x in (-60, -30, 20, 48)) +
            f'<ellipse cx="96" cy="-24" rx="28" ry="24" fill="#fff" stroke="{INK}" stroke-width="4"/><ellipse cx="112" cy="-14" rx="12" ry="9" fill="#f3b8b0"/>')
def fibre(length, col=INK, y=0, w=4):
    """A wavy fibre of the given length in px, starting at x=0."""
    pts = " ".join(f"{x:.0f},{y + 6*math.sin(x/9):.1f}" for x in range(0, int(length)+1, 3))
    return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'

def jute(col=GREEN):
    """Tall jute stalks with long leaves."""
    s = ""
    for x in (-36, 0, 36):
        s += f'<path d="M{x},80 V-80" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
        for k, y in enumerate((-60, -25, 10)):
            d = -1 if (k + x//36) % 2 else 1
            s += f'<path d="M{x},{y} q{18*d},-20 {34*d},-6 q{-14*d},16 {-34*d},6z" fill="#5e9a4a"/>'
    return s
def hank(col=GOLD):
    """A twisted bundle (hank) of long fibre, e.g. jute or flax."""
    s = f'<path d="M-20,-75 C-30,-20 -10,20 -22,75 H22 C10,20 30,-20 20,-75z" fill="{col}"/>'
    s += "".join(f'<path d="M{x},-72 C{x-8},-20 {x+6},20 {x-4},72" stroke="rgba(0,0,0,.18)" stroke-width="2" fill="none"/>' for x in (-10, 0, 10))
    return s + f'<rect x="-26" y="-12" width="52" height="12" rx="4" fill="{BROWN}"/>'
def stem_section(col=GREEN):
    """Cross-section of a bast plant stem: outer skin, ring of fibre bundles, woody core."""
    s = f'<circle r="80" fill="#cfe3c0" stroke="{col}" stroke-width="8"/><circle r="50" fill="#e9dcc0" stroke="{BROWN}" stroke-width="3"/><circle r="14" fill="{PAPER}"/>'
    return s + "".join(f'<circle cx="{66*math.cos(a*math.pi/8):.1f}" cy="{66*math.sin(a*math.pi/8):.1f}" r="8" fill="{GOLD}"/>' for a in range(16))

def chips(col="#e9eef5"):
    """A small heap of polymer chips (pellets), the raw form of polyester or nylon before melting."""
    pos = [(-48,40),(-24,40),(0,40),(24,40),(48,40),(-36,18),(-12,18),(12,18),(36,18),(-24,-4),(0,-4),(24,-4),(-12,-26),(12,-26),(0,-48)]
    return "".join(f'<rect x="{x-11}" y="{y-9}" width="22" height="18" rx="6" fill="{col}" stroke="{GREY}" stroke-width="3"/>' for x, y in pos)
def rollers(col=SKY):
    """Two pairs of rollers stretching (drawing) a filament: the second pair turns faster."""
    s = f'<line x1="-90" y1="0" x2="90" y2="0" stroke="{col}" stroke-width="4"/>'
    for x, r in ((-50, 26), (50, 26)):
        s += f'<circle cx="{x}" cy="{-r}" r="{r}" fill="{GREY}" stroke="{INK}" stroke-width="3"/><circle cx="{x}" cy="{r}" r="{r}" fill="{GREY}" stroke="{INK}" stroke-width="3"/>'
    return s

def pulp(col="#fbf8f0"):
    """A stack of dissolving pulp sheets (purified wood cellulose), the raw material of viscose and lyocell."""
    s = "".join(f'<rect x="{-70+k*4}" y="{30-k*18}" width="140" height="22" rx="3" fill="{col}" stroke="{TAN}" stroke-width="3"/>' for k in range(5))
    return s + f'<rect x="-6" y="-62" width="12" height="112" fill="{BROWN}" opacity=".5"/>'
def bath(col=SKY, label_text=""):
    """A spinning bath: a tank of liquid with filaments coming out of a spinneret into it."""
    s = f'<path d="M-80,-20 V60 H80 V-20" fill="none" stroke="{INK}" stroke-width="5"/><rect x="-77" y="0" width="154" height="57" fill="{col}" opacity=".45"/>'
    s += "".join(f'<line x1="{x}" y1="-60" x2="{x}" y2="45" stroke="#fff" stroke-width="4"/><line x1="{x}" y1="-60" x2="{x}" y2="45" stroke="{INK}" stroke-width="1.5"/>' for x in (-20, 0, 20))
    s += f'<rect x="-36" y="-80" width="72" height="20" rx="4" fill="{GREY}"/>'
    return s + (label(0, 40, label_text, 18, 800) if label_text else "")

def card_drum(col=DENIM):
    """A carding machine: a big wire-covered drum with a web of fibre coming off as a sliver."""
    teeth = "".join(f'<line x1="{60*math.cos(a*math.pi/12):.1f}" y1="{60*math.sin(a*math.pi/12):.1f}" x2="{70*math.cos(a*math.pi/12):.1f}" y2="{70*math.sin(a*math.pi/12):.1f}" stroke="{INK}" stroke-width="3"/>' for a in range(24))
    return (f'<circle r="60" fill="{col}"/>{teeth}<circle r="16" fill="{GREY}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M60,30 C80,40 90,55 95,75" stroke="#fff" stroke-width="12" fill="none"/><path d="M60,30 C80,40 90,55 95,75" stroke="{TAN}" stroke-width="2" fill="none"/>')
def sliver_can(col=SKY):
    """A sliver can: a tall can with a soft rope of fibre (sliver) coiled on top."""
    coils = "".join(f'<ellipse cx="0" cy="{-44+k*7}" rx="44" ry="10" fill="#fff" stroke="{TAN}" stroke-width="3"/>' for k in range(3))
    return f'<rect x="-50" y="-40" width="100" height="120" rx="8" fill="{col}"/><rect x="-50" y="-40" width="100" height="12" fill="rgba(0,0,0,.2)"/>{coils}'
def bobbin(col=GOLD):
    """A ring-spinning bobbin: a tall tube with yarn wound around its middle."""
    wraps = "".join(f'<line x1="-26" y1="{y}" x2="26" y2="{y-6}" stroke="rgba(0,0,0,.18)" stroke-width="2"/>' for y in range(-40, 50, 9))
    return (f'<rect x="-8" y="-85" width="16" height="170" rx="6" fill="{TAN}"/><path d="M-18,-50 H18 L28,-30 V50 L18,62 H-18 L-28,50 V-30z" fill="{col}"/>{wraps}')
def twisted(direction="Z", col=DENIM, h=150):
    """A short length of yarn showing S or Z twist (slant of the fibres matches the middle of the letter)."""
    d = 1 if direction == "Z" else -1
    s = f'<rect x="-22" y="{-h/2}" width="44" height="{h}" rx="20" fill="{col}"/>'
    s += "".join(f'<line x1="{-20*d}" y1="{y+14}" x2="{20*d}" y2="{y-14}" stroke="#fff" stroke-width="4" stroke-linecap="round"/>' for y in range(int(-h/2)+22, int(h/2)-10, 18))
    return s

def ply(c1=GREEN, c2=GOLD, h=150):
    """A 2-ply yarn: two strands twisted round each other, drawn as a rope of alternating slanted segments."""
    return "".join(f'<ellipse cx="0" cy="{y}" rx="26" ry="11" fill="{(c1, c2)[k % 2]}" stroke="#fff" stroke-width="2" transform="rotate(35 0 {y})"/>' for k, y in enumerate(range(int(-h/2)+12, int(h/2)-8, 15)))

def strand(w=24, col=DENIM, h=200):
    """A straight upright yarn of thickness w with Z-twist lines: use different w to compare yarn counts."""
    s = f'<rect x="{-w/2:.1f}" y="{-h/2}" width="{w:.1f}" height="{h}" rx="{w/3:.1f}" fill="{col}"/>'
    return s + "".join(f'<line x1="{-w/2+1:.1f}" y1="{y+w*0.35:.1f}" x2="{w/2-1:.1f}" y2="{y-w*0.35:.1f}" stroke="#fff" stroke-width="2.5" opacity=".8"/>' for y in range(int(-h/2)+16, int(h/2)-8, 14))
def yarn_type(kind, col=DENIM, c2=GOLD, n=300):
    """A horizontal length of yarn, n px long: spun, filament, textured, core, slub or melange."""
    o = -n/2
    if kind == "filament":
        return "".join(f'<line x1="{o}" y1="{y}" x2="{-o}" y2="{y}" stroke="{col}" stroke-width="4"/>' for y in range(-15, 16, 6))
    if kind == "textured":
        return "".join('<polyline points="' + " ".join(f"{o+x:.0f},{k*8 + 10*math.sin(x/8 + k*1.7):.1f}" for x in range(0, n+1, 2)) + f'" fill="none" stroke="{col}" stroke-width="3"/>' for k in range(-2, 3))
    if kind == "slub":
        half = lambda x: 9 + 15*sum(math.exp(-((x-c)/22)**2) for c in (n*0.22, n*0.56, n*0.85))
        up = [f"{o+x:.0f},{-half(x):.1f}" for x in range(0, n+1, 4)]; dn = [f"{o+x:.0f},{half(x):.1f}" for x in range(n, -1, -4)]
        return (f'<polygon points="{" ".join(up+dn)}" fill="{col}"/>'
                + "".join(f'<line x1="{o+x-4}" y1="{half(x)*0.8:.1f}" x2="{o+x+4}" y2="{-half(x)*0.8:.1f}" stroke="#fff" stroke-width="2.5" opacity=".7"/>' for x in range(10, n-4, 14)))
    if kind == "core":
        wrap = "".join(f'<line x1="{o+x}" y1="17" x2="{o+x+12}" y2="-17" stroke="#fff" stroke-width="2.5" opacity=".8"/>' for x in range(4, int(n*0.68)-14, 14))
        return (f'<rect x="{o}" y="-5" width="{n}" height="10" rx="4" fill="{c2}"/><rect x="{o}" y="-19" width="{n*0.68:.0f}" height="38" rx="8" fill="{col}"/>{wrap}')
    body = f'<rect x="{o}" y="-17" width="{n}" height="34" rx="12" fill="{col}"/>'
    if kind == "melange":
        cs = ["#fff", INK, GREY, "#e8edf5"]
        return body + "".join(f'<line x1="{o+x}" y1="{12-(x*7)%9}" x2="{o+x+14}" y2="{-12+(x*5)%8}" stroke="{cs[(x//7)%4]}" stroke-width="3" stroke-linecap="round"/>' for x in range(8, n-18, 7))
    hairs = "".join(f'<path d="M{o+x},{-16*d} q8,{-10*d} {14},{-9*d}" fill="none" stroke="{col}" stroke-width="2"/>' for k, x in enumerate(range(12, n-20, 17)) for d in ((1, -1)[k % 2],))
    return body + hairs + "".join(f'<line x1="{o+x}" y1="13" x2="{o+x+12}" y2="-13" stroke="#fff" stroke-width="2.5" opacity=".8"/>' for x in range(8, n-16, 16))

def beam(col=DENIM, r=60, core=GREY):
    """A warp beam or cloth roll seen from the side (end-on): rings of yarn or fabric on a core."""
    rings = "".join(f'<circle r="{k}" fill="none" stroke="rgba(255,255,255,.4)" stroke-width="2.5"/>' for k in range(24, int(r)-4, 9))
    return f'<circle r="{r}" fill="{col}"/>{rings}<circle r="14" fill="{core}" stroke="{INK}" stroke-width="3"/>'
def harness(eye_y=0, col=GREEN, top=-120, bottom=120):
    """A harness frame with a heddle seen from the side; the warp passes through the eye at eye_y."""
    return (f'<line x1="0" y1="{eye_y+top}" x2="0" y2="{eye_y+bottom}" stroke="{col}" stroke-width="6"/>'
            f'<rect x="-13" y="{eye_y+top-9}" width="26" height="18" rx="4" fill="{col}"/><rect x="-13" y="{eye_y+bottom-9}" width="26" height="18" rx="4" fill="{col}"/>'
            f'<ellipse cx="0" cy="{eye_y}" rx="8" ry="13" fill="#fff" stroke="{col}" stroke-width="5"/>')
def reed(h=180, col=RED):
    """The reed (beating comb) seen from the side."""
    return f'<rect x="-6" y="{-h/2}" width="12" height="{h}" rx="4" fill="{col}"/><rect x="-14" y="{h/2-6}" width="28" height="20" rx="5" fill="{BROWN}"/>'
def shuttle(col=BROWN):
    """A weaving shuttle with a pirn of weft yarn inside, about 160 px long."""
    return (f'<path d="M-80,0 Q-50,-26 0,-26 Q50,-26 80,0 Q50,26 0,26 Q-50,26 -80,0z" fill="{col}"/><rect x="-42" y="-13" width="84" height="26" rx="12" fill="{PAPER}"/>'
            f'<rect x="-34" y="-8" width="62" height="16" rx="7" fill="{GOLD}"/>')
def plain_weave(ends=8, picks=6, gap=50, w=26, warp=DENIM, weft=GOLD, selvedge=True):
    """Plain weave close-up from (0,0): upright warp ends, crosswise weft picks, weft turning back at the edges."""
    W, H = (ends-1)*gap, (picks-1)*gap; s = ""
    if selvedge:
        for j in range(picks-1):
            x, d = (W+gap*.55, 1) if j % 2 == 0 else (-gap*.55, 0)
            s += f'<path d="M{x},{j*gap} A{gap/2},{gap/2} 0 0 {d} {x},{(j+1)*gap}" fill="none" stroke="{weft}" stroke-width="{w}"/>'
    s += "".join(f'<rect x="{i*gap-w/2}" y="{-gap*.9}" width="{w}" height="{H+gap*1.8}" rx="5" fill="{warp}"/>' for i in range(ends))
    for j in range(picks):
        s += f'<rect x="{-gap*.55-1}" y="{j*gap-w/2}" width="{W+gap*1.1+2}" height="{w}" fill="{weft}"/>'
        s += "".join(f'<rect x="{i*gap-w/2}" y="{j*gap-w/2-5}" width="{w}" height="{w+10}" fill="{warp}"/><path d="M{i*gap-w/2},{j*gap-w/2-5} v{w+10} M{i*gap+w/2},{j*gap-w/2-5} v{w+10}" stroke="{PAPER}" stroke-width="3"/>' for i in range(ends) if (i+j) % 2 == 0)
    return s

def weave(up, ends=10, picks=10, gap=30, w=22, warp=DENIM, weft=GOLD):
    """Any weave close-up from (0,0). up(i, j) says if warp end i lies on top of weft pick j (j counts downwards).
    Plain: (i+j)%2==0. Right-hand 3/1 twill: (i+j)%4!=0. 5-end warp satin: (i-2*j)%5!=0."""
    W, H, e = ends*gap, picks*gap, (gap-w)/2
    s = f'<rect width="{W}" height="{H}" fill="#e9e2d0"/>'
    s += "".join(f'<rect x="{i*gap+e}" y="0" width="{w}" height="{H}" fill="{warp}" opacity=".55"/>' for i in range(ends))
    for j in range(picks):
        s += f'<rect x="0" y="{j*gap+e}" width="{W}" height="{w}" fill="{weft}"/>'
    for i in range(ends):
        j = 0
        while j < picks:
            if not up(i, j): j += 1; continue
            k = j
            while k < picks and up(i, k): k += 1
            y1 = 0 if j == 0 else j*gap+1; y2 = H if k == picks else k*gap-1
            s += f'<rect x="{i*gap+e}" y="{y1}" width="{w}" height="{y2-y1}" rx="6" fill="{warp}" stroke="{PAPER}" stroke-width="1.5"/>'
            j = k
    return s
def float_line(over, under=1, n=12, gap=50, amp=24, col=DENIM, weft=GOLD, r=12):
    """One warp yarn seen from the side, passing over and under a row of n weft yarns (circles), from (0,0)."""
    side = [-1 if k % (over+under) < over else 1 for k in range(n)]
    d = f"M{-gap/2:.0f},{side[0]*amp}"
    for k in range(n):
        x = k*gap
        d += f" L{x+gap*.2:.0f},{side[k]*amp}"
        if k < n-1: d += f" C{x+gap*.5:.0f},{side[k]*amp} {x+gap*.5:.0f},{side[k+1]*amp} {x+gap*.8:.0f},{side[k+1]*amp}"
    d += f" L{(n-.5)*gap:.0f},{side[-1]*amp}"
    dots = "".join(f'<circle cx="{k*gap}" cy="0" r="{r}" fill="{weft}" stroke="{INK}" stroke-width="2.5"/>' for k in range(n))
    return dots + f'<path d="{d}" fill="none" stroke="{col}" stroke-width="9" stroke-linecap="round"/>'

def _line(pts, col, w):
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>'
def _clip(W, H, inner, key):
    return f'<clipPath id="{key}"><rect width="{W:.0f}" height="{H:.0f}" rx="8"/></clipPath><g clip-path="url(#{key})"><rect width="{W:.0f}" height="{H:.0f}" fill="{PAPER}"/>{inner}</g>'
def weft_loops(col, wales=6, courses=5, sx=84, sy=60, w=11, key="wl"):
    """Weft knit (single jersey face) close-up from (0,0), size wales*sx by courses*sy.
    col(r, c) gives the colour of the loop in course r (0 = bottom) and wale c."""
    W, H = wales*sx, courses*sy; A, B, N = sx*.22, sy*.76, 48
    def pt(r, c, t):  # t from 0 to 2*pi is one loop, its head at pi
        return (c*sx + t/(2*math.pi)*sx + A*math.sin(2*t), H - sy*(r+.5) + B*math.cos(t))
    seg = lambda r, c, a, b, n: [pt(r, c, a + (b-a)*k/n) for k in range(n+1)]
    def cross(p, q, u, v):
        d = (q[0]-p[0])*(v[1]-u[1]) - (q[1]-p[1])*(v[0]-u[0])
        if abs(d) < 1e-9: return None
        a = ((u[0]-p[0])*(v[1]-u[1]) - (u[1]-p[1])*(v[0]-u[0]))/d; b = ((u[0]-p[0])*(q[1]-p[1]) - (u[1]-p[1])*(q[0]-p[0]))/d
        return a if 0 <= a < 1 and 0 <= b < 1 else None
    base, over = "", ""; T = 2*math.pi
    for r in range(-1, courses+1):
        row = "M" + " L".join(f"{x:.1f},{y:.1f}" for c in range(wales) for x, y in seg(r, c, 0, T, N))
        base += f'<path d="{row}" fill="none" stroke="{PAPER}" stroke-width="{w+5}" stroke-linejoin="round"/>'
        for c in range(wales): base += _line(seg(r, c, -.05, T+.05, N), col(r, c), w)
    # where the feet of the next course meet the legs of this course, the legs lie on top
    old = seg(0, 0, 0, T, 120); nxt = [q for c in (-1, 0, 1) for q in seg(1, c, 0, T, 120)]; hits = []
    for i in range(120):
        for j in range(len(nxt)-1):
            a = cross(old[i], old[i+1], nxt[j], nxt[j+1])
            if a is not None: hits.append((i+a)/120*T)
    hits = [t for t in hits if abs(t-math.pi) > max(abs(h-math.pi) for h in hits)*.75]
    for r in range(-1, courses+1):
        for c in range(wales):
            for t in hits: over += _line(seg(r, c, t-.3, t+.3, 10), PAPER, w+5) + _line(seg(r, c, t-.4, t+.4, 12), col(r, c), w)
    return _clip(W, H, base+over, key)
def warp_loops(col, wales=6, courses=5, sx=84, sy=60, w=10, key="wp"):
    """Warp knit (simple tricot) close-up from (0,0). Each yarn k makes a loop in wale k, then in wale k+1, and so on
    (a zigzag up the fabric). col(k) gives the colour of yarn k (from -1 to wales-1)."""
    W, H = wales*sx, courses*sy; f, L, back, front = sx*.13, sy*.62, "", ""
    y = lambda r: H - sy*(r+.5); wale = lambda k, r: (k + r % 2 + .5)*sx
    for r in range(-1, courses+1):
        for k in range(-1, wales):
            x = wale(k, r); n = -1 if r % 2 else 1; x2 = wale(k, r+1)
            run = [(x+f*n, y(r)+L), (x2+f*n, y(r+1)+L)]
            back += _line(run, PAPER, w*.8+5) + _line(run, col(k), w*.8)
    for r in range(-1, courses+1):
        for k in range(-1, wales):
            x, b, h = wale(k, r), sx*.36, sy*.72
            d = (f"M{x-f:.1f},{y(r)+L:.1f} C{x-f:.1f},{y(r)+L*.3:.1f} {x-b:.1f},{y(r)+L*.1:.1f} {x-b:.1f},{y(r)-h*.35:.1f} C{x-b:.1f},{y(r)-h*1.15:.1f} {x+b:.1f},{y(r)-h*1.15:.1f} {x+b:.1f},{y(r)-h*.35:.1f} "
                 f"C{x+b:.1f},{y(r)+L*.1:.1f} {x+f:.1f},{y(r)+L*.3:.1f} {x+f:.1f},{y(r)+L:.1f}")
            front += f'<path d="{d}" fill="none" stroke="{PAPER}" stroke-width="{w+5}"/><path d="{d}" fill="none" stroke="{col(k)}" stroke-width="{w}" stroke-linecap="round"/>'
    return _clip(W, H, back+front, key)
def latch_needle(latch="open", col="#7d8594", h=230):
    """A latch needle seen from the side, hook top at (0,0), stem going down h px. latch: open or closed."""
    s = f'<path d="M0,{h} V16 C0,-8 32,-8 32,16 V26" fill="none" stroke="{col}" stroke-width="11" stroke-linecap="round"/>'
    s += (f'<path d="M3,78 L31,34" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>' if latch == "closed"
          else f'<path d="M3,78 L33,118" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
    return s + f'<circle cx="0" cy="78" r="5" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'

def stitches(kinds, rows=6, sx=26, sy=26, col=DENIM, back=None):
    """A simple knit swatch from (0,0). kinds is one letter per wale: K = face loops (a column of Vs), P = back loops (rows of arcs)."""
    W, H = len(kinds)*sx, rows*sy; back = back or col; s = f'<rect width="{W}" height="{H}" rx="6" fill="#dfe7f1"/>'
    for c, k in enumerate(kinds):
        x = c*sx + sx/2
        if k == "P": s += f'<rect x="{c*sx}" y="0" width="{sx}" height="{H}" fill="rgba(27,29,34,.13)"/>'
        for r in range(rows):
            y = r*sy
            if k == "K": s += "".join(f'<path d="M{x+d*sx*.33:.1f},{y+sy*.2:.1f} L{x+d*sx*.1:.1f},{y+sy*.82:.1f}" stroke="{col}" stroke-width="{sx*.28:.1f}" stroke-linecap="round"/>' for d in (-1, 1))
            else: s += f'<path d="M{x-sx*.36:.1f},{y+sy*.74:.1f} Q{x:.1f},{y-sy*.12:.1f} {x+sx*.36:.1f},{y+sy*.74:.1f}" fill="none" stroke="{back}" stroke-width="{sx*.2:.1f}" stroke-linecap="round"/>'
    return s
def fuzz(W, H, col="#c9d6e6", n=420, seed=3, hair=("#ffffff", "#eef3f9", "#9fb4cd")):
    """A brushed, fluffy surface from (0,0)."""
    import random; q = random.Random(seed); s = f'<rect width="{W}" height="{H}" rx="6" fill="{col}"/>'
    for _ in range(n):
        x, y, a = q.uniform(8, W-8), q.uniform(8, H-8), q.uniform(0, 6.28); dx, dy = 7*math.cos(a), 7*math.sin(a)
        s += f'<path d="M{x-dx:.1f},{y-dy:.1f} Q{x+dy*.8:.1f},{y-dx*.8:.1f} {x+dx:.1f},{y+dy:.1f}" fill="none" stroke="{q.choice(hair)}" stroke-width="2" stroke-linecap="round"/>'
    return s
def needle_yarn(kind, n=6, gap=44, d=46, c1=DENIM, c2=GOLD):
    """Needles (dots) seen from above and the path of the yarn, from (0,0). kind: jersey, rib or interlock."""
    dot = lambda x, y: f'<circle cx="{x:.0f}" cy="{y}" r="7" fill="{INK}"/>'
    def path(pts, col):  # pts = (x, y, side): side -1 wraps over the top of the dot, 1 wraps under it
        s = f"M{pts[0][0]-gap*.5:.1f},{0 if kind != 'jersey' else pts[0][1]+15}"
        for x, y, u in pts:
            s += (f" C{x-gap*.12:.1f},{y-u*22:.1f} {x-24:.1f},{y+u*18:.1f} {x:.1f},{y+u*18:.1f} C{x+24:.1f},{y+u*18:.1f} {x+gap*.12:.1f},{y-u*22:.1f} {x+gap*.5 if kind != 'interlock' else x+gap*.5:.1f},{0 if kind != 'jersey' else y+15}")
        return f'<path d="{s}" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round"/>'
    if kind == "jersey": pts = [(k*gap, 0, -1) for k in range(n)]; return path(pts, c1) + "".join(dot(x, y) for x, y, _ in pts)
    if kind == "rib": pts = [(k*gap, -d if k % 2 else d, -1 if k % 2 else 1) for k in range(n)]; return path(pts, c1) + "".join(dot(x, y) for x, y, _ in pts)
    a = [(k*gap, -d if k % 2 else d, -1 if k % 2 else 1) for k in range(n)]; b = [(x, -y, -u) for x, y, u in a]
    return path(b, c2) + path(a, c1) + "".join(dot(x, y) for x, y, _ in a+b)
def loopback(n=6, gap=46, brushed=False, face=DENIM, pile=GOLD, seed=5):
    """French terry seen from the side, from (0,0): a jersey face on top and loops hanging below. brushed=True gives fleece."""
    import random; q = random.Random(seed); W = n*gap; s = ""
    if brushed:
        for _ in range(n*70):
            x, h = q.uniform(4, W-4), q.uniform(24, 66); e = q.uniform(-16, 16)
            s += f'<path d="M{x:.1f},14 Q{x+e:.1f},{14+h*.5:.1f} {x+e*.3+q.uniform(-10, 10):.1f},{14+h:.1f}" fill="none" stroke="{q.choice([pile, "#dcc262", "#b08d1c"])}" stroke-width="1.8" stroke-linecap="round"/>'
    else:
        for k in range(n):
            x = k*gap + gap/2
            s += f'<path d="M{x-8:.1f},12 C{x-30:.1f},84 {x+30:.1f},84 {x+8:.1f},12" fill="none" stroke="{pile}" stroke-width="7"/>'
    s += f'<rect x="0" y="-14" width="{W}" height="30" rx="8" fill="{face}"/>'
    return s + "".join(f'<path d="M{x},-7 q7,14 14,0" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="3"/>' for x in range(8, W-16, 22))

def balance(reading="1.80 g", col=DENIM):
    """A lab balance with a digital display. The top of the pan is at y=0, so draw the sample just above it."""
    return (f'<rect x="-78" y="0" width="156" height="12" rx="6" fill="{GREY}"/><rect x="-14" y="12" width="28" height="20" fill="{GREY}"/>'
            f'<path d="M-80,32 H80 L100,104 H-100z" fill="{col}"/><rect x="-62" y="46" width="124" height="42" rx="6" fill="#dff0e4"/>' + label(0, 77, reading, 27, 800))

# ---- ready-made layouts ----
def wrap_label(x, y, t, width, size=18, weight=600, fill=INK, anchor="middle", lh=1.32):
    """Text broken into lines that fit width (px); y is the baseline of the first line."""
    limit = width/(size*(0.56 if weight >= 700 else 0.53)); lines = [""]
    for word in str(t).split():
        if lines[-1] and len(lines[-1]) + 1 + len(word) > limit: lines.append(word)
        else: lines[-1] = (lines[-1] + " " + word).strip()
    return "".join(label(x, round(y + k*size*lh, 1), l, size, weight, fill, anchor) for k, l in enumerate(lines))
def icon_cards(items, y=140, h=430, gap=22, icon_y=95, arrows=False, size=18, head=24):
    """A row of cards. items = (heading, text, icon svg, colour). arrows=True joins them as a flow."""
    n = len(items); gap = 44 if arrows else gap; w = (1120 - gap*(n-1))/n; s = ""
    for k, (t, sub, icon, col) in enumerate(items):
        x = 40 + k*(w+gap); cx = x + w/2
        s += card(x, y, w, h, top=col) + g(cx, y+icon_y, 0.72, icon)
        s += wrap_label(cx, y+icon_y+100, t, w-24, head, 800, col if col not in (GOLD, TAN) else BROWN)
        s += wrap_label(cx, y+icon_y+100+head*1.32*(1 if len(t)*head*.56 <= w-24 else 2)+6, sub, w-28, size, 600, MUTED)
        if arrows and k < n-1: s += arrow(x+w+5, y+h/2, x+w+gap-5, y+h/2, 4)
    return s
def table(head, rows, widths, y=135, rh=62, size=18, col=DENIM):
    """A simple table: head = column names, widths in px (sum 1120). The first column is bold."""
    s = f'<rect x="40" y="{y}" width="1120" height="46" rx="8" fill="{col}"/>'; x = 40
    for t, w in zip(head, widths): s += label(x+14, y+30, t, 19, 800, "#fff", "start"); x += w
    for r, row in enumerate(rows):
        yy = y + 50 + r*rh; x = 40
        s += f'<rect x="40" y="{yy}" width="1120" height="{rh-4}" rx="6" fill="{"#fff" if r % 2 == 0 else "#faf7ef"}"/>'
        for c, (t, w) in enumerate(zip(row, widths)):
            wt = 800 if c == 0 else 600; two = len(t)*size*(.56 if c == 0 else .53) > w-24
            s += wrap_label(x+14, yy + rh/2 + (-size*.32 if two else size*.25), t, w-24, size, wt, INK, "start", 1.2); x += w
    return s
def bars(rows, y=150, rh=80, x0=380, full=640, top=None):
    """Horizontal bars. rows = (label, sub-label, value, text shown, colour)."""
    top = top or max(r[2] for r in rows); s = ""
    for k, (t, sub, v, txt, col) in enumerate(rows):
        yy = y + k*rh; w = max(4, v/top*full)
        s += label(x0-18, yy+(24 if sub else 34), t, 22, 800, INK, "end") + (label(x0-18, yy+47, sub, 16, 600, MUTED, "end") if sub else "")
        s += f'<rect x="{x0}" y="{yy}" width="{w:.0f}" height="{min(52, rh-18)}" rx="8" fill="{col}"/>' + label(x0+w+14, yy+34, txt, 23, 800, INK, "start")
    return s
def range_bars(rows, y=150, rh=70, x0=330, full=780, lo=0, hi=600, tick=100, unit=""):
    """Floating bars for low-to-high ranges. rows = (label, sub-label, low, high, text shown, colour)."""
    px = lambda v: x0 + (v-lo)/(hi-lo)*full; bottom = y + rh*len(rows); s = ""
    for v in range(lo, hi+1, tick):
        s += f'<line x1="{px(v):.0f}" y1="{y-8}" x2="{px(v):.0f}" y2="{bottom}" stroke="#d9d2c0" stroke-width="2"/>' + label(round(px(v)), bottom+26, f"{v}{unit}", 17, 700, MUTED)
    for k, (t, sub, a, b, txt, col) in enumerate(rows):
        yy = y + k*rh; m = yy + (rh-14)/2
        s += label(x0-22, m-1 if sub else m+8, t, 22, 800, INK, "end") + (label(x0-22, m+21, sub, 16, 600, MUTED, "end") if sub else "")
        s += f'<rect x="{px(a):.0f}" y="{yy+4}" width="{px(b)-px(a):.0f}" height="{rh-22}" rx="8" fill="{col}"/><rect x="{px(b)+5:.0f}" y="{m-16:.0f}" width="{14+11.5*len(txt):.0f}" height="34" fill="#fff"/>' + label(round(px(b)+12), m+8, txt, 21, 800, INK, "start")
    return s
def worker(col=DENIM):
    """A garment worker with a safety helmet."""
    return (f'<path d="M-60,80 V40 Q-60,5 0,5 Q60,5 60,40 V80z" fill="{col}"/><circle cx="0" cy="-28" r="32" fill="#c98f66"/>'
            f'<path d="M-38,-34 A38,38 0 0 1 38,-34z" fill="{GOLD}"/><rect x="-46" y="-38" width="92" height="9" rx="4" fill="{GOLD}"/>')
def sun(col=GOLD):
    return f'<circle r="34" fill="{col}"/>' + "".join(f'<line x1="{46*math.cos(a*math.pi/4):.0f}" y1="{46*math.sin(a*math.pi/4):.0f}" x2="{70*math.cos(a*math.pi/4):.0f}" y2="{70*math.sin(a*math.pi/4):.0f}" stroke="{col}" stroke-width="10" stroke-linecap="round"/>' for a in range(8))
def bulb(col=GOLD): return f'<path d="M-24,35 C-24,10 -48,0 -48,-32 A48,48 0 0 1 48,-32 C48,0 24,10 24,35z" fill="{col}"/><rect x="-22" y="40" width="44" height="12" rx="4" fill="{GREY}"/><rect x="-18" y="56" width="36" height="12" rx="4" fill="{GREY}"/>'
def coin(col=GOLD): return "".join(f'<ellipse cx="0" cy="{50-k*22}" rx="58" ry="20" fill="{col}" stroke="{BROWN}" stroke-width="4"/>' for k in range(5))
def recycle(col=GREEN):
    """Three arrows chasing each other in a ring."""
    s = ""
    for k in range(3):
        a, b = k*2*math.pi/3, k*2*math.pi/3 + 1.55
        x1, y1, x2, y2 = (52*f(t) for t in (a, b) for f in (math.cos, math.sin))
        s += f'<path d="M{x1:.1f},{y1:.1f} A52,52 0 0 1 {x2:.1f},{y2:.1f}" fill="none" stroke="{col}" stroke-width="18"/>'
        s += f'<path d="M0,-22 L30,0 L0,22z" fill="{col}" transform="translate({x2:.1f},{y2:.1f}) rotate({math.degrees(b)+90:.0f})"/>'
    return s
def paper(col=GREEN, mark="✓"): return f'<rect x="-52" y="-70" width="104" height="140" rx="8" fill="#fff" stroke="{INK}" stroke-width="4"/>' + "".join(f'<rect x="-34" y="{y}" width="68" height="7" rx="3" fill="{GREY}"/>' for y in (-48, -30, -12)) + f'<circle cx="22" cy="36" r="24" fill="{col}"/>' + label(22, 45, mark, 26, 800, "#fff")

def jeans(col=DENIM, fade=None, fade_op=.75, key="jn", extra=""):
    """A pair of five-pocket jeans, about 180 px tall. fade = colour of worn patches on the thighs and knees (key must be unique per canvas).
    extra = more SVG drawn on the legs."""
    leg = "M-46,-88 H46 L62,88 H12 L0,-22 L-12,88 H-62z"
    s = f'<clipPath id="{key}"><path d="{leg}"/></clipPath><path d="{leg}" fill="{col}"/>'
    if fade:
        s += (f'<radialGradient id="{key}f"><stop offset="0" stop-color="{fade}" stop-opacity="{fade_op}"/><stop offset="1" stop-color="{fade}" stop-opacity="0"/></radialGradient><g clip-path="url(#{key})">'
              + "".join(f'<ellipse cx="{x}" cy="{y}" rx="24" ry="{r}" fill="url(#{key}f)"/>' for x, y, r in ((-29, -18, 38), (29, -18, 38), (-35, 36, 24), (35, 36, 24))) + '</g>')
    s += f'<g clip-path="url(#{key})">{extra}</g>'
    st = f'fill="none" stroke="{GOLD}" stroke-width="2.5" stroke-dasharray="5 3"'
    s += f'<path d="M-47,-74 H47" {st}/><path d="M-42,-52 Q-20,-50 -18,-73 M42,-52 Q20,-50 18,-73" {st}/><path d="M0,-73 V-24 M9,-73 V-46 Q8,-36 0,-34" {st}/><path d="M-60,80 H-13 M13,80 H60" {st}/>'
    s += "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#b8703a"/>' for x, y in ((-41,-53), (-19,-72), (41,-53), (19,-72)))
    return s + f'<circle cx="0" cy="-81" r="5" fill="#b8703a"/>'
def indigo_yarn(r=70, ring=20, col=DENIM, core="#fbf8f0", worn=False):
    """Cut end of a ring-dyed yarn: a blue ring round a white core of fibres. worn=True rubs the ring away along the top."""
    s = f'<circle r="{r}" fill="{core}" stroke="{TAN}" stroke-width="2"/>'
    a = r - ring/2
    if worn: s += f'<path d="M{-a*.77:.1f},{-a*.64:.1f} A{a},{a} 0 1 0 {a*.77:.1f},{-a*.64:.1f}" fill="none" stroke="{col}" stroke-width="{ring}"/>'
    else: s += f'<circle r="{a}" fill="none" stroke="{col}" stroke-width="{ring}"/>'
    dots = [(0, 0)] + [(q*math.cos(k*2*math.pi/n + q), q*math.sin(k*2*math.pi/n + q)) for q, n in ((16, 6), (32, 11)) if q < r-ring-5 for k in range(n)]
    return s + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="none" stroke="{TAN}" stroke-width="2.5"/>' for x, y in dots)

def save(path, svg):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(svg)

def flame(col="#e07b28"):
    """A gas flame, base at (0,0), about 60 px tall."""
    return f'<path d="M0,-60 C6,-36 24,-28 20,-10 A20,16 0 0 1 -20,-10 C-22,-26 -6,-34 0,-60z" fill="{col}"/><path d="M0,-32 C4,-20 11,-15 9,-6 A9,7 0 0 1 -9,-6 C-10,-15 -3,-19 0,-32z" fill="#f7d774"/>'
def cloth(c1="#fff", c2="#eee", line="#b9b2a0", size=150, n=7):
    """A square swatch of plain-woven cloth in pale colours, with an outline round each yarn."""
    s = size/n; o = -size/2
    out = f'<rect x="{o}" y="{o}" width="{size}" height="{size}" fill="{c2}" stroke="{line}" stroke-width="3"/>'
    return out + "".join(f'<rect x="{o+i*s+2:.1f}" y="{o+j*s+2:.1f}" width="{s-4:.1f}" height="{s-4:.1f}" rx="4" fill="{c1 if (i+j)%2==0 else c2}" stroke="{line}" stroke-width="1.5"/>' for i in range(n) for j in range(n))
def ribbon_fibre(n=400, w=44, turns=4, col="#f3ead2", line=BROWN):
    """A raw cotton fibre from the side: a flat, twisted ribbon n px long, centred on (0,0)."""
    f = lambda x: w/2*(.22 + .78*abs(math.cos(math.pi*turns*x/n)))
    up = [(x-n/2, -f(x)) for x in range(0, n+1, 4)]; dn = [(x-n/2, f(x)) for x in range(n, -1, -4)]
    s = f'<polygon points="{" ".join(f"{x:.0f},{y:.1f}" for x, y in up+dn)}" fill="{col}" stroke="{line}" stroke-width="3" stroke-linejoin="round"/>'
    for k in range(turns):
        x = (k+.5)*n/turns - n/2
        s += f'<path d="M{x-24:.0f},{-w*.36:.0f} Q{x-8:.0f},{-w*.05:.0f} {x+24:.0f},{w*.36:.0f}" fill="none" stroke="{line}" stroke-width="3"/>'
    return s

def tuft(cols=("#1f4e8c",), size=70, n=70, seed=5):
    """A loose tuft of fibre, centred on (0,0). cols = colours of the curly fibres."""
    import random; q = random.Random(seed); s = ""
    for _ in range(n):
        a, r = q.uniform(0, 6.28), size*.62*math.sqrt(q.random()); x, y, t = r*math.cos(a)*1.15, r*math.sin(a)*.85, q.uniform(0, 6.28)
        dx, dy = size*.3*math.cos(t), size*.3*math.sin(t)
        s += f'<path d="M{x-dx:.1f},{y-dy:.1f} Q{x+dy:.1f},{y-dx:.1f} {x+dx:.1f},{y+dy:.1f}" fill="none" stroke="{q.choice(cols)}" stroke-width="5" stroke-linecap="round"/>'
    return s
def check_cloth(base="#fff", c1=DENIM, c2=RED, size=120):
    """A yarn-dyed check: coloured warp and weft stripes crossing on a pale base."""
    o = -size/2; s = f'<rect x="{o}" y="{o}" width="{size}" height="{size}" fill="{base}"/>'
    for f, w, c in ((.08, .2, c1), (.39, .06, c2), (.55, .2, c1), (.86, .06, c2)):
        s += f'<rect x="{o+f*size:.1f}" y="{o}" width="{w*size:.1f}" height="{size}" fill="{c}" opacity=".6"/><rect x="{o}" y="{o+f*size:.1f}" width="{size}" height="{w*size:.1f}" fill="{c}" opacity=".6"/>'
    return s + f'<rect x="{o}" y="{o}" width="{size}" height="{size}" fill="none" stroke="{INK}" stroke-width="2" opacity=".45"/>'
def heather(size=120, base="#c6cad1", cols=("#3a3f49", "#ffffff", "#8d939e"), n=260, seed=9):
    """A heather (melange) swatch: short flecks of different coloured fibre."""
    import random; q = random.Random(seed); o = -size/2; s = f'<rect x="{o}" y="{o}" width="{size}" height="{size}" fill="{base}"/>'
    for _ in range(n):
        x, y = q.uniform(o+7, -o-7), q.uniform(o+3, -o-3)
        s += f'<line x1="{x-5:.1f}" y1="{y+1:.1f}" x2="{x+5:.1f}" y2="{y-1:.1f}" stroke="{q.choice(cols)}" stroke-width="2.4" stroke-linecap="round"/>'
    return s + f'<rect x="{o}" y="{o}" width="{size}" height="{size}" fill="none" stroke="{INK}" stroke-width="2" opacity=".45"/>'
def dye_tank(liquor=SKY, op=.4, inner="", w=200, h=170):
    """An open dye tank, centred on (0,0), filled with liquor. inner = SVG drawn in the bath."""
    return (f'<rect x="{-w/2}" y="{-h/2+30}" width="{w}" height="{h-30}" rx="8" fill="#fff"/><rect x="{-w/2}" y="{-h/2+30}" width="{w}" height="{h-30}" rx="8" fill="{liquor}" opacity="{op}"/>{inner}'
            f'<path d="M{-w/2},{-h/2} V{h/2-10} Q{-w/2},{h/2} {-w/2+10},{h/2} H{w/2-10} Q{w/2},{h/2} {w/2},{h/2-10} V{-h/2}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')

def flower(petal=RED, centre=GOLD, leaf=None, r=20):
    """A simple printed motif, centred on (0,0). Pass petal=None, centre=None or leaf=None to leave a colour out."""
    s = ""
    if leaf: s += f'<path d="M0,{r*.6} V{r*2.1}" stroke="{leaf}" stroke-width="{r*.22:.1f}"/><path d="M0,{r*1.75} q{r*.9},{-r*.9} {r*1.3},{-r*.2} q{-r*.5},{r*.7} {-r*1.3},{r*.2}z" fill="{leaf}"/>'
    if petal: s += "".join(f'<circle cx="{r*.72*math.cos(a*math.pi*.4-math.pi/2):.1f}" cy="{r*.72*math.sin(a*math.pi*.4-math.pi/2):.1f}" r="{r*.52:.1f}" fill="{petal}"/>' for a in range(5))
    return s + (f'<circle r="{r*.4:.1f}" fill="{centre}"/>' if centre else "")
def print_cloth(ground="#fff", petal=RED, centre=GOLD, size=130, leaf=None):
    """A swatch with a repeating flower print on a coloured ground."""
    o = -size/2; q = size/4
    s = f'<rect x="{o}" y="{o}" width="{size}" height="{size}" rx="4" fill="{ground}" stroke="{INK}" stroke-width="2" stroke-opacity=".5"/>'
    return s + "".join(g(x, y, 1, flower(petal, centre, leaf, size*.125)) for x, y in ((-q, -q), (q, -q), (0, 0), (-q, q), (q, q)))
def flat_screen(col=RED):
    """A flat printing screen (frame + mesh) with a flower stencil and a squeegee pulling paste across."""
    mesh = "".join(f'<path d="M{x},-52 V52" stroke="{GREY}" stroke-width="1" opacity=".5"/>' for x in range(-66, 67, 11)) + "".join(f'<path d="M-72,{y} H72" stroke="{GREY}" stroke-width="1" opacity=".5"/>' for y in range(-44, 45, 11))
    return (f'<rect x="-84" y="-64" width="168" height="128" rx="6" fill="{BROWN}"/><rect x="-72" y="-52" width="144" height="104" fill="#eef3f7"/>{mesh}'
            f'{g(26, 0, 1, flower(col, None, None, 30))}<rect x="-58" y="-48" width="18" height="96" rx="4" fill="{INK}"/><rect x="-40" y="-46" width="12" height="92" rx="4" fill="{col}"/>')
def rotary_screen(col=DENIM, w=170, r=42):
    """A rotary printing screen: a perforated cylinder seen from the side, with a flower stencil."""
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{INK}" opacity=".35"/>' for x in range(int(-w/2)+14, int(w/2)-6, 10) for y in range(-r+10, r-4, 10))
    return (f'<rect x="{-w/2-20}" y="-7" width="{w+40}" height="14" rx="5" fill="{INK}"/><rect x="{-w/2}" y="{-r}" width="{w}" height="{2*r}" fill="#dfe4ea" stroke="{GREY}" stroke-width="3"/>{dots}'
            + "".join(g(x, 0, 1, flower(col, None, None, 20)) for x in (-w*.28, 0, w*.28))
            + f'<rect x="{-w/2-6}" y="{-r-4}" width="12" height="{2*r+8}" rx="5" fill="{BROWN}"/><rect x="{w/2-6}" y="{-r-4}" width="12" height="{2*r+8}" rx="5" fill="{BROWN}"/>')
def inkjet_head():
    """An inkjet print head on a rail, dropping tiny drops of four inks (cyan, magenta, yellow, black)."""
    cols = ("#19a3d8", "#d6307f", "#f0c419", INK)
    s = f'<rect x="-90" y="-62" width="180" height="10" rx="5" fill="{GREY}"/><rect x="-52" y="-72" width="104" height="58" rx="8" fill="{DENIM}"/>'
    for k, c in enumerate(cols):
        x = -36 + k*24
        s += f'<rect x="{x-8}" y="-62" width="16" height="30" rx="3" fill="{c}" stroke="#fff" stroke-width="2"/>' + "".join(f'<circle cx="{x+(j%2)*5-2}" cy="{-2+j*13}" r="3.6" fill="{c}"/>' for j in range(4))
    return s
def heat_press():
    """A heat press: hot top plate, printed paper, fabric and bottom plate, with arrows of heat going down."""
    s = f'<rect x="-10" y="-84" width="20" height="26" fill="{GREY}"/><rect x="-80" y="-60" width="160" height="26" rx="6" fill="{RED}"/>'
    s += "".join(f'<path d="M{x},-28 q6,6 0,12 t0,12" fill="none" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>' for x in (-54, -18, 18, 54))
    s += f'<rect x="-74" y="4" width="148" height="10" fill="#fff" stroke="{INK}" stroke-width="2"/>' + "".join(f'<rect x="{x}" y="14" width="22" height="6" fill="{c}"/>' for x, c in ((-62, RED), (-28, GOLD), (6, GREEN), (40, DENIM)))
    return s + f'<rect x="-74" y="28" width="148" height="12" fill="#cfe3f3" stroke="{INK}" stroke-width="2"/><rect x="-84" y="46" width="168" height="16" rx="4" fill="{INK}"/>'
def woven_side(n=7, pitch=30, r=9, warp=DENIM, weft=GOLD, flat=1.0):
    """Woven fabric cut open and seen from the side, centred on (0,0): round weft ends with one warp yarn waving over and under.
    A small pitch shows a shorter, tighter fabric. flat below 1 presses the yarns flatter."""
    x0 = -(n-1)*pitch/2; a = (r+5)*flat
    d = f"M{x0-pitch/2:.1f},0" + "".join(f" Q{x0+k*pitch:.1f},{(-2*a if k%2 else 2*a):.1f} {x0+k*pitch+pitch/2:.1f},0" for k in range(n))
    s = "".join(f'<ellipse cx="{x0+k*pitch:.1f}" cy="0" rx="{r/flat**.5:.1f}" ry="{r*flat:.1f}" fill="{weft}" stroke="{BROWN}" stroke-width="2"/>' for k in range(n))
    return s + f'<path d="{d}" fill="none" stroke="{warp}" stroke-width="{6 if flat == 1 else 4.5}" stroke-linecap="round"/>'
def pile_side(lo, hi, n=40, W=190, lean=10, base=DENIM, hair=SKY, seed=4):
    """Fabric from the side with fibre ends standing up between lo and hi px tall. The fabric surface is at y=0, centred on x=0."""
    import random; q = random.Random(seed); s = ""
    for k in range(n):
        x = -W/2 + 5 + k*(W-10)/max(n-1, 1); h = q.uniform(lo, hi); e = q.uniform(-lean, lean)
        s += f'<path d="M{x:.1f},2 Q{x-e*.4:.1f},{-h*.5:.1f} {x+e:.1f},{-h:.1f}" fill="none" stroke="{hair}" stroke-width="2.4" stroke-linecap="round"/>'
    return s + f'<rect x="{-W/2}" y="0" width="{W}" height="20" rx="6" fill="{base}"/>'
def crease_cloth(col="#dfe9f4", creased=True):
    """A flat square of cloth, with or without creases."""
    s = f'<rect x="-60" y="-55" width="120" height="110" rx="8" fill="{col}" stroke="{DENIM}" stroke-width="4"/>'
    if creased: s += f'<path d="M-50,-30 L-14,-10 L8,-38 M-40,34 L-6,8 L26,24 L50,-4 M-14,-10 L-6,8 M26,24 L30,46" fill="none" stroke="{DENIM}" stroke-width="3" opacity=".7"/>'
    return s

def fibre_web(W=200, H=60, n=40, col=SKY, w=3, seed=3, length=70):
    """A loose web of fibres lying in all directions inside a W x H box centred on (0,0). Small w and large n give a fine, dense web."""
    import random; q = random.Random(seed); s = ""
    for k in range(n):
        a = q.uniform(-.5, .5) if H < W/2 else q.uniform(0, math.pi); dx, dy = length/2*math.cos(a), length/2*math.sin(a)
        mx, my = max(0, W/2-abs(dx)), max(0, H/2-abs(dy)); x, y, b = q.uniform(-mx, mx), q.uniform(-my, my), q.uniform(-10, 10)
        dy = max(-H/2, min(H/2, dy))
        s += f'<path d="M{x-dx:.1f},{y-dy:.1f} Q{x+b:.1f},{y-b:.1f} {x+dx:.1f},{y+dy:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    return s
def web_side(loft=40, W=190, col=SKY, n=30, seed=3):
    """A fibre web seen from the side, loft px thick: a big loft is an unbonded web, a small one a bonded fabric."""
    return f'<rect x="{-W/2}" y="{-loft/2}" width="{W}" height="{loft}" rx="8" fill="{col}" opacity=".15"/>' + fibre_web(W-6, loft-4, n, col, 2.6, seed, 60)
def face_mask(col="#cfe3f3"):
    """A pleated disposable face mask with ear loops."""
    return (f'<path d="M-62,-34 C-112,-40 -112,40 -62,34 M62,-34 C112,-40 112,40 62,34" fill="none" stroke="{GREY}" stroke-width="5"/>'
            f'<path d="M-66,-44 Q0,-58 66,-44 V44 Q0,64 -66,44z" fill="{col}" stroke="{DENIM}" stroke-width="4"/>'
            + "".join(f'<path d="M-64,{y} Q0,{y-6} 64,{y}" fill="none" stroke="{DENIM}" stroke-width="3" opacity=".6"/>' for y in (-18, 2, 22)))
def seat_belt(col=DENIM):
    """A strip of woven seat belt webbing with its metal tongue and red-button buckle."""
    lines = "".join(f'<line x1="{x}" y1="-80" x2="{x}" y2="-6" stroke="#fff" stroke-width="2" opacity=".5"/>' for x in (-16, -8, 0, 8, 16))
    return (f'<rect x="-24" y="-80" width="48" height="76" fill="{col}"/>{lines}<path d="M-34,-10 H34 V10 H16 V30 H-16 V10 H-34z" fill="{GREY}" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="-30" y="26" width="60" height="54" rx="8" fill="{INK}"/><rect x="-18" y="36" width="36" height="16" rx="4" fill="{RED}"/>')
def road_layers():
    """A road cut open: road surface, stones, a geotextile layer, soil."""
    stones = "".join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="9" fill="{GREY}" stroke="{MUTED}" stroke-width="2"/>' for y in (-12, 6) for x in range(-66 + (y > 0)*8, 74, 26))
    return f'<rect x="-84" y="-50" width="168" height="26" rx="4" fill="{INK}"/>' + "".join(f'<rect x="{x}" y="-40" width="26" height="5" fill="#fff"/>' for x in (-64, -13, 38)) + stones + f'<rect x="-84" y="18" width="168" height="9" fill="{SKY}"/><rect x="-84" y="27" width="168" height="38" rx="4" fill="{BROWN}"/>'
def car(col=RED):
    return (f'<path d="M-88,30 V4 Q-86,-8 -60,-10 L-34,-42 H28 L58,-10 Q88,-8 88,8 V30z" fill="{col}"/><path d="M-42,-10 L-26,-32 H-6 V-10z M4,-10 V-32 H24 L42,-10z" fill="#e6f3fb"/>'
            + "".join(f'<circle cx="{x}" cy="32" r="18" fill="{INK}"/><circle cx="{x}" cy="32" r="7" fill="{GREY}"/>' for x in (-48, 48)))
def tent(col=GREEN):
    return f'<path d="M0,-56 L84,56 H-84z" fill="{col}"/><path d="M0,-20 L26,56 H-26z" fill="{INK}" opacity=".7"/><line x1="0" y1="-66" x2="0" y2="-50" stroke="{BROWN}" stroke-width="6"/>'
def air_filter(col=SKY):
    """A pleated filter panel in a frame, with air arrows left out."""
    return f'<rect x="-66" y="-54" width="132" height="108" rx="6" fill="#fff" stroke="{INK}" stroke-width="7"/>' + "".join(f'<path d="M{x},-44 l8,8 l-8,8 l8,8 l-8,8 l8,8 l-8,8 l8,8 l-8,8 l8,8 l-8,8" fill="none" stroke="{col}" stroke-width="5"/>' for x in range(-52, 50, 16))
def stadium(col=DENIM):
    """A building with a light fabric (membrane) roof held by masts."""
    return (f'<rect x="-76" y="10" width="152" height="46" fill="{TAN}"/>' + "".join(f'<rect x="{x}" y="24" width="18" height="32" fill="{BROWN}"/>' for x in (-58, -9, 40))
            + f'<path d="M-90,12 Q-60,-6 -45,-50 Q-25,-8 0,-8 Q25,-8 45,-50 Q60,-6 90,12z" fill="#fff" stroke="{col}" stroke-width="5" stroke-linejoin="round"/>')

# ---- AI in textiles icons (course ai-future-textiles) ----
def chip(col=DENIM, t="AI"):
    """A computer chip with a short word on it."""
    pins = "".join(f'<rect x="{x-5}" y="-76" width="10" height="152" fill="{GREY}"/><rect x="-76" y="{x-5}" width="152" height="10" fill="{GREY}"/>' for x in (-36, -12, 12, 36))
    return pins + f'<rect x="-58" y="-58" width="116" height="116" rx="14" fill="{col}"/><rect x="-42" y="-42" width="84" height="84" rx="8" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="3"/>' + label(0, 15, t, 42, 800, "#fff")
def camera(col=INK):
    return f'<rect x="-70" y="-38" width="140" height="92" rx="14" fill="{col}"/><rect x="-28" y="-58" width="56" height="26" rx="6" fill="{col}"/><circle cx="0" cy="8" r="34" fill="#fff"/><circle cx="0" cy="8" r="25" fill="{SKY}"/><circle cx="-8" cy="0" r="8" fill="#fff"/><circle cx="52" cy="-22" r="6" fill="{RED}"/>'
def phone(inner="", col=INK): return f'<rect x="-46" y="-80" width="92" height="160" rx="14" fill="{col}"/><rect x="-38" y="-64" width="76" height="124" rx="4" fill="#eef6fc"/><circle cx="0" cy="70" r="5" fill="{GREY}"/>{inner}'
def moth(col="#a08a66"):
    return f'<path d="M0,-6 C-26,-44 -74,-36 -66,2 C-60,26 -22,24 0,10z" fill="{col}"/><path d="M0,-6 C26,-44 74,-36 66,2 C60,26 22,24 0,10z" fill="{col}"/><circle cx="-38" cy="-8" r="8" fill="#6d5a3d"/><circle cx="38" cy="-8" r="8" fill="#6d5a3d"/><ellipse cx="0" cy="8" rx="9" ry="30" fill="#6d5a3d"/><path d="M-3,-20 Q-12,-42 -24,-46 M3,-20 Q12,-42 24,-46" stroke="#6d5a3d" stroke-width="4" fill="none"/>'
def spider_web(col=GREY, r=90):
    pt = lambda a, d: (d*math.cos(a*math.pi/4), d*math.sin(a*math.pi/4))
    s = "".join(f'<line x1="0" y1="0" x2="{pt(a,r)[0]:.0f}" y2="{pt(a,r)[1]:.0f}" stroke="{col}" stroke-width="3"/>' for a in range(8))
    for d in (.28, .52, .76, .96):
        q = [pt(a, r*d) for a in range(9)]; path = f"M{q[0][0]:.0f},{q[0][1]:.0f}"
        for a in range(8): c = pt(a+.5, r*d*.78); path += f" Q{c[0]:.0f},{c[1]:.0f} {q[a+1][0]:.0f},{q[a+1][1]:.0f}"
        s += f'<path d="{path}" fill="none" stroke="{col}" stroke-width="3"/>'
    return s
def spider(col=INK):
    legs = "".join(f'<path d="M0,0 Q{sx*34},{y-18} {sx*52},{y+14}" stroke="{col}" stroke-width="5" fill="none"/>' for sx in (-1, 1) for y in (-26, -8, 10, 28))
    return legs + f'<ellipse cx="0" cy="14" rx="22" ry="28" fill="{col}"/><circle cx="0" cy="-20" r="15" fill="{col}"/><circle cx="-5" cy="-24" r="3" fill="#fff"/><circle cx="5" cy="-24" r="3" fill="#fff"/>'
def robot_arm(col=GOLD):
    """A robot arm reaching to the right; the gripper hangs at about (70,-8)."""
    return (f'<rect x="-86" y="58" width="84" height="22" rx="6" fill="{GREY}"/><path d="M-44,58 L-62,-30" stroke="{col}" stroke-width="26" stroke-linecap="round"/><path d="M-62,-30 L40,-66" stroke="{col}" stroke-width="22" stroke-linecap="round"/><path d="M40,-66 L70,-34" stroke="{col}" stroke-width="16" stroke-linecap="round"/>'
            f'<circle cx="-44" cy="56" r="15" fill="#fff" stroke="{col}" stroke-width="7"/><circle cx="-62" cy="-30" r="15" fill="#fff" stroke="{col}" stroke-width="7"/><circle cx="40" cy="-66" r="12" fill="#fff" stroke="{col}" stroke-width="6"/><path d="M52,-8 V-22 Q70,-44 88,-22 V-8" fill="none" stroke="{GREY}" stroke-width="9" stroke-linecap="round"/>')
def handkerchief(col="#fff", dot=RED):
    """A soft cloth held by its top point, hanging in folds from (0,-60)."""
    return f'<path d="M0,-60 C-10,-20 -58,20 -50,72 Q-38,58 -26,78 Q-12,60 0,82 Q12,60 26,78 Q40,58 52,70 C56,20 12,-20 0,-60z" fill="{col}" stroke="#b9b2a0" stroke-width="3"/><path d="M-4,-40 C-10,0 -30,30 -28,68 M3,-38 C4,10 2,40 2,72 M6,-36 C14,0 32,30 28,68" stroke="#b9b2a0" stroke-width="3" fill="none"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{dot}"/>' for x, y in ((-18, 30), (14, 40), (-38, 56), (38, 54), (-8, 4)))
def speech(t, w=220, h=70, col="#fff"): return f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="16" fill="{col}"/><path d="M{-w/2+34},{h/2-2} l-10,26 l34,-26z" fill="{col}"/>' + label(0, 9, t, 24, 800)

NIGHT = "#0e2444"
METER = [("On a computer", "Only a model or a design"), ("In a lab", "Shown to work in tests"), ("In a trial", "Real users, small scale"), ("At work", "Used in ordinary business"), ("Everywhere", "Nobody notices it")]
METER_COL = ["#9aa1ad", SKY, GOLD, GREEN, DENIM]
def meter(level, heading, good, missing):
    """Reality Meter. level 1-5 (0 = show the scale only), then what is proven and what is missing."""
    s = title("The Reality Meter", heading)
    for k, (t, sub) in enumerate(METER):
        x = 40 + k*226; on = level == 0 or k < level; here = k+1 == level
        s += f'<rect x="{x}" y="150" width="216" height="{190 if level else 330}" rx="14" fill="{METER_COL[k] if on else "#e6e0d0"}"' + (f' stroke="{INK}" stroke-width="6"' if here else "") + '/>'
        f = "#fff" if on and k != 2 else INK; f = f if on else MUTED
        s += label(x+108, 222 if level else 250, k+1, 62, 800, f) + label(x+108, 270 if level else 320, t, 23, 800, f) + wrap_label(x+108, 300 if level else 360, sub, 196, 17 if level else 20, 600, f)
    if level:
        x = 40 + (level-1)*226 + 108
        s += f'<path d="M{x-18},372 L{x+18},372 L{x},348z" fill="{INK}"/>'
        for xx, t, txt, c in ((40, "What is proven", good, GREEN), (611, "What is missing", missing, RED)):
            s += card(xx, 378, 549, 200, top=c) + label(xx+26, 424, t, 24, 800, c, "start") + wrap_label(xx+26, 462, txt, 500, 21, 600, INK, "start", 1.4)
    else: s += label(600, 545, "It shows how far an idea has travelled. It does not say if the idea is good.", 23, 800)
    return s
def hero(n, big, art):
    """Dark opening picture: clue number and a big question on the left, art (drawn around 0,0) on the right."""
    lines = "".join(label(64, 250+k*76, t, 64, 800, "#fff", "start") for k, t in enumerate(big))
    thread = f'<path d="M0,560 C180,500 300,620 480,560 S760,470 900,560 S1120,600 1200,540" fill="none" stroke="{GOLD}" stroke-width="5"/>'
    return (f'<rect width="1200" height="675" fill="{NIGHT}"/><circle cx="890" cy="310" r="245" fill="#173a69"/>{thread}'
            f'<rect x="64" y="112" width="{150 if n < 10 else 166}" height="46" rx="23" fill="{GOLD}"/>' + label(139 if n < 10 else 147, 144, f"CLUE {n}", 25, 800) + lines
            + label(64, 250+len(big)*76+2, "The Thinking Thread", 26, 700, "#9fd0ef", "start") + g(890, 310, 1, art))
