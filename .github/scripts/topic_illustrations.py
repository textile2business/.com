# Draws the T2B topic illustrations used in news posts (assets/news/topics/*.jpg).
# Run: python3 topic_illustrations.py OUTDIR, then screenshot each HTML at 1200x675
# with headless Chrome and save as JPEG in assets/news/topics/.
import math, os, sys
OUT = sys.argv[1]
IND="#1d3a6b";IND2="#2c4f8a";RED="#b23a2e";GOLD="#c9a227";GREEN="#3d6b4f";GREEN2="#0a7a4a"
SKY="#1ea0e6";PAPER="#f4f0e6";CREAM="#fdfcf9";INK="#1b1d22";TAN="#d9c9a3";BROWN="#8a5a3b";GREY="#9aa1ad"

def star(cx,cy,r,fill):
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*0.42
        pts.append(f"{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'
def coin(cx,cy,n,col=GOLD):
    s=""
    for i in range(n):
        y=cy-i*16
        s+=f'<ellipse cx="{cx}" cy="{y+8}" rx="60" ry="18" fill="#9c7a12"/><rect x="{cx-60}" y="{y-8}" width="120" height="16" fill="#a8841a"/><ellipse cx="{cx}" cy="{y-8}" rx="60" ry="18" fill="{col}" stroke="#9c7a12" stroke-width="2"/>'
    return s
def parcel(x,y,w,h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#c9a77a" stroke="#8a6a44" stroke-width="3"/>'
            f'<rect x="{x+w/2-12}" y="{y}" width="24" height="{h}" fill="#e8d9b8"/>'
            f'<rect x="{x+16}" y="{y+h-40}" width="{w*0.3}" height="22" fill="{CREAM}" stroke="#8a6a44" stroke-width="2"/>')
def person(x,y,col,s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="-130" r="34" fill="#c68b59"/>'
            f'<path d="M-35,-128 a35,35 0 0 1 70,0 q-35,-22 -70,0z" fill="{INK}"/>'
            f'<path d="M-62,0 v-60 q0,-48 62,-48 q62,0 62,48 v60z" fill="{col}"/></g>')
def shirt(cx,cy,col,s=1):
    return (f'<g transform="translate({cx},{cy}) scale({s})"><path d="M-40,-70 l-60,30 l22,48 l28,-12 v104 h100 v-104 l28,12 l22,-48 l-60,-30 q-30,26 -60,0z" fill="{col}"/>'
            f'<path d="M-40,-70 q30,26 60,0" fill="none" stroke="rgba(0,0,0,.25)" stroke-width="5"/></g>')

S={}
S["cotton"]=("Cotton", "#e3d7b3", f'''
<rect x="0" y="520" width="1200" height="155" fill="#6f8f5a"/>
''' + "".join(f'<ellipse cx="{x}" cy="{535+ (i%2)*40}" rx="70" ry="26" fill="#58784a"/>' for i,x in enumerate(range(40,1200,110))) + "".join(
f'<circle cx="{x+dx}" cy="{528+(i%2)*40+dy}" r="9" fill="#fff"/>' for i,x in enumerate(range(40,1200,110)) for dx,dy in [(-25,-10),(20,-6)]) + f'''
<path d="M600,640 C590,520 610,420 600,300" stroke="{BROWN}" stroke-width="16" fill="none" stroke-linecap="round"/>
<path d="M602,470 C520,440 470,400 440,330" stroke="{BROWN}" stroke-width="11" fill="none" stroke-linecap="round"/>
<path d="M600,420 C680,390 730,340 760,270" stroke="{BROWN}" stroke-width="11" fill="none" stroke-linecap="round"/>
''' + "".join(
 f'<g transform="translate({cx},{cy})">' + "".join(f'<path d="M0,40 L{40*math.cos(a):.0f},{40+40*math.sin(a):.0f}" stroke="#6b4428" stroke-width="10" stroke-linecap="round"/>' for a in [0.3,1.2,2.0,2.8]) +
 '<circle cx="-38" cy="-4" r="44" fill="#fff" stroke="#e1d9c6" stroke-width="3"/><circle cx="38" cy="-4" r="44" fill="#fff" stroke="#e1d9c6" stroke-width="3"/><circle cx="0" cy="-40" r="46" fill="#fff" stroke="#e1d9c6" stroke-width="3"/><circle cx="0" cy="20" r="44" fill="#fff" stroke="#e1d9c6" stroke-width="3"/></g>'
 for cx,cy in [(600,250),(430,290),(770,225)]))

S["garment-factory"]=("Garment making","#cfd9ea",f'''
<rect x="230" y="500" width="740" height="40" rx="8" fill="{INK}"/>
<path d="M330,500 v-60 h80 v60z" fill="{IND2}"/>
<rect x="300" y="235" width="560" height="90" rx="40" fill="{IND}"/>
<rect x="740" y="235" width="120" height="270" rx="30" fill="{IND}"/>
<rect x="300" y="300" width="100" height="110" rx="14" fill="{IND}"/>
<rect x="318" y="268" width="420" height="12" rx="6" fill="{GOLD}"/>
<line x1="350" y1="410" x2="350" y2="470" stroke="{GREY}" stroke-width="6"/>
<circle cx="890" cy="290" r="52" fill="{IND2}" stroke="{INK}" stroke-width="8"/><circle cx="890" cy="290" r="12" fill="{CREAM}"/>
<rect x="560" y="185" width="40" height="52" rx="6" fill="{RED}"/><rect x="552" y="182" width="56" height="10" rx="4" fill="{BROWN}"/><rect x="552" y="230" width="56" height="10" rx="4" fill="{BROWN}"/>
<path d="M580,190 C480,170 420,200 352,410" stroke="{RED}" stroke-width="3" fill="none"/>
<path d="M150,478 L720,470 L760,500 L190,508z" fill="{RED}"/>
<path d="M190,486 L350,482" stroke="{CREAM}" stroke-width="4" stroke-dasharray="14 10"/>
<rect x="800" y="560" width="70" height="70" rx="8" fill="#c9a77a"/>
<circle cx="980" cy="600" r="34" fill="{SKY}"/><circle cx="980" cy="600" r="10" fill="{CREAM}"/>
<circle cx="1060" cy="600" r="34" fill="{GOLD}"/><circle cx="1060" cy="600" r="10" fill="{CREAM}"/>
''')

S["wages-pay"]=("Wages and pay","#d8e6d3",f'''
<g transform="rotate(-12 430 340)"><rect x="250" y="250" width="330" height="170" rx="12" fill="#5f9a6b" stroke="#2f5d3a" stroke-width="4"/><circle cx="415" cy="335" r="46" fill="#88bf92"/><rect x="270" y="270" width="290" height="130" rx="8" fill="none" stroke="#a6d2ad" stroke-width="3"/></g>
<g transform="rotate(-3 470 360)"><rect x="290" y="280" width="330" height="170" rx="12" fill="#6aa877" stroke="#2f5d3a" stroke-width="4"/><circle cx="455" cy="365" r="46" fill="#94c99e"/><rect x="310" y="300" width="290" height="130" rx="8" fill="none" stroke="#b5dbbb" stroke-width="3"/></g>
<rect x="560" y="330" width="260" height="190" rx="10" fill="{TAN}" stroke="#a08a5c" stroke-width="4"/><path d="M560,340 L690,430 L820,340" fill="none" stroke="#a08a5c" stroke-width="4"/>
<rect x="600" y="470" width="110" height="14" rx="7" fill="#a08a5c"/>
{coin(870,560,6)}{coin(1000,560,3)}{coin(300,580,2)}
<path d="M870,300 L870,170" stroke="{RED}" stroke-width="22" stroke-linecap="round"/><path d="M820,215 L870,160 L920,215" fill="none" stroke="{RED}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>
''')

cont_cols=[RED,SKY,GOLD,GREEN2,IND2,"#d86a3c"]
S["shipping-exports"]=("Shipping and exports","#cde3f1",f'''
<path d="M130,330 v-200 h20 v200" fill="{GOLD}"/><path d="M140,140 h260 v18 h-260z" fill="{GOLD}"/><line x1="380" y1="158" x2="380" y2="260" stroke="{INK}" stroke-width="3"/>
''' + "".join(f'<rect x="{300+c*90}" y="{350-r*46}" width="86" height="42" rx="3" fill="{cont_cols[(c*3+r)%6]}"/><line x1="{315+c*90}" y1="{356-r*46}" x2="{315+c*90}" y2="{386-r*46}" stroke="rgba(0,0,0,.2)" stroke-width="3"/><line x1="{335+c*90}" y1="{356-r*46}" x2="{335+c*90}" y2="{386-r*46}" stroke="rgba(0,0,0,.2)" stroke-width="3"/><line x1="{355+c*90}" y1="{356-r*46}" x2="{355+c*90}" y2="{386-r*46}" stroke="rgba(0,0,0,.2)" stroke-width="3"/>' for c in range(6) for r in range(3 if c<5 else 2)) + f'''
<rect x="860" y="240" width="90" height="155" fill="{CREAM}" stroke="{INK}" stroke-width="4"/><rect x="872" y="256" width="66" height="22" fill="{SKY}"/><rect x="884" y="200" width="20" height="40" fill="{RED}"/>
<path d="M230,395 L1010,395 L960,500 L290,500z" fill="{IND}"/><path d="M240,420 L1000,420" stroke="{RED}" stroke-width="14"/>
<path d="M0,500 q50,-22 100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 V675 H0z" fill="#3a83b8"/>
<path d="M0,560 q50,-18 100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 V675 H0z" fill="#2a6a9c"/>
''')

S["trade-tariffs"]=("Trade and tariffs","#ead6cf",f'''
<circle cx="330" cy="330" r="150" fill="{SKY}"/><path d="M250,250 q40,-30 70,10 q30,40 -10,70 q-40,30 -30,80 q-50,-20 -60,-70 q-10,-60 30,-90z M380,220 q50,10 70,60 q-30,10 -50,-10 q-20,-20 -20,-50z M390,340 q60,-10 60,40 q-20,50 -60,60 q-20,-60 0,-100z" fill="#5fae6a"/>
<circle cx="330" cy="330" r="150" fill="none" stroke="{IND}" stroke-width="8"/>
<rect x="540" y="150" width="330" height="420" rx="12" fill="{CREAM}" stroke="#c8c0ad" stroke-width="4"/>
''' + "".join(f'<rect x="580" y="{200+i*42}" width="{250 if i%3 else 180}" height="14" rx="7" fill="#d8d2c2"/>' for i in range(5)) + f'''
<circle cx="705" cy="470" r="62" fill="none" stroke="{RED}" stroke-width="10"/><text x="705" y="495" font-family="Inter" font-weight="900" font-size="72" fill="{RED}" text-anchor="middle">%</text>
<g transform="rotate(18 930 330)"><rect x="880" y="380" width="120" height="40" rx="6" fill="{RED}"/><rect x="925" y="300" width="30" height="80" fill="{BROWN}"/><ellipse cx="940" cy="290" rx="44" ry="30" fill="{BROWN}"/><rect x="870" y="420" width="140" height="16" rx="4" fill="{INK}"/></g>
''')

S["eu-policy"]=("EU rules and policy","#d3dbef",f'''
<rect x="200" y="160" width="480" height="320" rx="16" fill="#003399"/>''' + "".join(star(440+110*math.cos(i*math.pi/6),320+110*math.sin(i*math.pi/6),22,"#ffcc00") for i in range(12)) + f'''
<rect x="190" y="160" width="14" height="460" rx="7" fill="{GREY}"/>
<rect x="640" y="250" width="330" height="380" rx="12" fill="{CREAM}" stroke="#c8c0ad" stroke-width="4"/>
<rect x="745" y="232" width="120" height="40" rx="10" fill="{GREY}"/>
''' + "".join(f'<path d="M680,{318+i*70} l18,18 l30,-34" fill="none" stroke="{GREEN2}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><rect x="750" y="{316+i*70}" width="{180 if i%2 else 150}" height="16" rx="8" fill="#d8d2c2"/>' for i in range(4)) + f'''
<g transform="rotate(35 980 470)"><rect x="960" y="330" width="34" height="220" rx="12" fill="{IND}"/><path d="M960,550 l17,40 l17,-40z" fill="{GOLD}"/></g>
''')

S["uk-market"]=("UK high street","#e7d3d6",f'''
<rect x="0" y="560" width="1200" height="115" fill="#b9b3a4"/><rect x="0" y="555" width="1200" height="10" fill="#8f897b"/>
<rect x="900" y="140" width="110" height="420" fill="#c9a77a"/><path d="M890,140 L955,40 L1020,140z" fill="{IND}"/><circle cx="955" cy="210" r="40" fill="{CREAM}" stroke="{INK}" stroke-width="6"/><path d="M955,210 v-26 M955,210 h20" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
''' + "".join(
f'<rect x="{80+i*200}" y="{260-(i%2)*40}" width="190" height="{300+(i%2)*40}" fill="{c}"/>'
f'<rect x="{95+i*200}" y="{280-(i%2)*40}" width="160" height="60" fill="{CREAM}" opacity=".9"/>'
f'<path d="M{80+i*200},390 h190 l-12,40 h-166z" fill="{a}"/>' + "".join(f'<rect x="{80+i*200+k*38}" y="390" width="19" height="40" fill="{CREAM}" opacity=".85"/>' for k in range(5)) +
f'<rect x="{95+i*200}" y="440" width="100" height="100" fill="#cfe3ef"/><rect x="{205+i*200}" y="450" width="50" height="110" fill="{INK}"/>'
for i,(c,a) in enumerate([(IND2,RED),("#e8dcc4",GREEN2),(RED,IND),("#e8dcc4",GOLD)])) + f'''
<g transform="translate(560,470)"><rect x="0" y="0" width="300" height="140" rx="18" fill="{RED}"/><rect x="0" y="65" width="300" height="8" fill="{CREAM}"/>''' + "".join(f'<rect x="{20+k*68}" y="14" width="52" height="40" rx="5" fill="#cfe3ef"/><rect x="{20+k*68}" y="84" width="52" height="36" rx="5" fill="#cfe3ef"/>' for k in range(4)) + f'''<circle cx="60" cy="145" r="26" fill="{INK}"/><circle cx="240" cy="145" r="26" fill="{INK}"/></g>
''')

S["retail-fashion"]=("Fashion retail","#ecdcc8",f'''
<rect x="210" y="150" width="780" height="16" rx="8" fill="{INK}"/><rect x="220" y="150" width="14" height="470" fill="{INK}"/><rect x="966" y="150" width="14" height="470" fill="{INK}"/>
<rect x="180" y="610" width="90" height="14" rx="7" fill="{INK}"/><rect x="930" y="610" width="90" height="14" rx="7" fill="{INK}"/>
''' + "".join(f'<path d="M{x},166 v16 q14,0 14,14 q0,14 -14,14 l-70,40 h140z" fill="none" stroke="{GREY}" stroke-width="5"/>' + shirt(x,330,c,1.05) for x,c in [(330,RED),(480,SKY),(630,GOLD),(780,GREEN2)]) + f'''
<path d="M880,166 v16 q14,0 14,14 q0,14 -14,14 l-60,40 h120z" fill="none" stroke="{GREY}" stroke-width="5"/>
<path d="M850,250 h60 l15,60 l45,230 h-180 l45,-230z" fill="{IND2}"/>
<g transform="rotate(-14 470 470)"><path d="M440,420 h70 v90 h-70 l-20,-45z" fill="{CREAM}" stroke="{INK}" stroke-width="3"/><circle cx="440" cy="465" r="7" fill="{INK}"/><text x="478" y="476" font-family="Inter" font-weight="800" font-size="28" fill="{RED}" text-anchor="middle">£</text></g>
''')

S["online-parcels"]=("Online shopping and parcels","#e8ddc6",f'''
<rect x="200" y="170" width="460" height="300" rx="16" fill="{INK}"/><rect x="220" y="190" width="420" height="260" rx="6" fill="#dbe7f3"/>
<rect x="150" y="470" width="560" height="28" rx="10" fill="#4a4f5a"/>
<path d="M330,260 h30 l30,110 h130 l26,-80 h-170" fill="none" stroke="{IND}" stroke-width="14" stroke-linejoin="round" stroke-linecap="round"/><circle cx="405" cy="400" r="14" fill="{IND}"/><circle cx="505" cy="400" r="14" fill="{IND}"/>
<circle cx="560" cy="240" r="22" fill="{RED}"/><text x="560" y="249" font-family="Inter" font-weight="800" font-size="26" fill="#fff" text-anchor="middle">1</text>
{parcel(720,420,220,170)}{parcel(760,270,170,150)}{parcel(950,470,130,120)}
''')

S["sustainability"]=("Sustainability and recycling","#d5e5d3",f'''
{shirt(600,350,GREEN2,1.6)}
<path d="M600,520 v-0" />
''' + "".join(f'<g transform="rotate({a} 600 340)"><path d="M600,90 A250,250 0 0 1 820,215" fill="none" stroke="{GREEN}" stroke-width="22" stroke-linecap="round"/><path d="M790,175 L835,228 L770,240z" fill="{GREEN}"/></g>' for a in (0,120,240)) + f'''
<path d="M220,560 q60,-120 170,-110 q-30,110 -170,110z" fill="#6aa877"/><path d="M220,560 q60,-50 140,-95" stroke="{GREEN}" stroke-width="4" fill="none"/>
<path d="M980,560 q-60,-120 -170,-110 q30,110 170,110z" fill="#6aa877"/><path d="M980,560 q-60,-50 -140,-95" stroke="{GREEN}" stroke-width="4" fill="none"/>
''')

S["chemicals-compliance"]=("Chemicals and compliance","#dde0ee",f'''
<path d="M300,170 h90 v120 l110,220 q12,40 -30,40 h-250 q-42,0 -30,-40 l110,-220z" fill="{CREAM}" stroke="{IND}" stroke-width="10" stroke-linejoin="round"/>
<path d="M250,420 h190 l50,95 q8,25 -20,25 h-250 q-28,0 -20,-25z" fill="{SKY}"/>
<circle cx="320" cy="470" r="12" fill="{CREAM}"/><circle cx="380" cy="500" r="8" fill="{CREAM}"/><circle cx="350" cy="380" r="10" fill="{SKY}"/>
<rect x="285" y="160" width="120" height="22" rx="8" fill="{IND}"/>
<path d="M560,200 h220 v300 h-220z" fill="{RED}"/>''' + "".join(f'<line x1="{570+k*20}" y1="205" x2="{570+k*20}" y2="495" stroke="rgba(255,255,255,.18)" stroke-width="6"/>' for k in range(11)) + f'''
<path d="M820,190 l140,50 v120 q0,110 -140,170 q-140,-60 -140,-170 v-120z" fill="{GREEN2}" stroke="{CREAM}" stroke-width="8"/>
<path d="M760,355 l45,45 l85,-90" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>
''')

S["market-prices"]=("Market prices","#e2dcc8",f'''
<rect x="190" y="130" width="820" height="440" rx="16" fill="{CREAM}" stroke="#c8c0ad" stroke-width="4"/>
''' + "".join(f'<line x1="250" y1="{190+i*80}" x2="960" y2="{190+i*80}" stroke="#e4e0d6" stroke-width="3"/>' for i in range(5)) + f'''
<line x1="250" y1="510" x2="960" y2="510" stroke="{INK}" stroke-width="4"/><line x1="250" y1="170" x2="250" y2="510" stroke="{INK}" stroke-width="4"/>
''' + "".join(f'<line x1="{x}" y1="{lo}" x2="{x}" y2="{hi}" stroke="{INK}" stroke-width="3"/><rect x="{x-14}" y="{min(o,c)}" width="28" height="{abs(o-c)}" fill="{GREEN2 if c<o else RED}"/>' for x,o,c,lo,hi in [(310,430,400,450,380),(380,400,420,440,390),(450,420,370,440,350),(520,370,340,390,320),(590,340,360,380,320),(660,360,300,370,280),(730,300,280,320,250),(800,280,300,320,260),(870,300,240,310,220),(930,240,210,260,190)]) + f'''
<path d="M300,420 L380,410 L450,380 L520,350 L590,350 L660,320 L730,285 L800,290 L870,260 L930,220" fill="none" stroke="{IND}" stroke-width="6" stroke-linejoin="round"/>
''')

S["trade-data"]=("Trade figures","#d6e2ec",f'''
<rect x="170" y="560" width="620" height="10" fill="{INK}"/>
''' + "".join(f'<rect x="{200+i*95}" y="{560-h}" width="70" height="{h}" rx="6" fill="{c}"/>' for i,(h,c) in enumerate([(150,IND2),(210,IND2),(190,IND2),(270,IND2),(320,IND),(380,RED)])) + f'''
<circle cx="900" cy="300" r="140" fill="{SKY}"/><path d="M830,220 q40,-30 70,10 q30,40 -10,70 q-40,30 -30,80 q-50,-20 -60,-70 q-10,-60 30,-90z M950,200 q50,10 70,60 q-30,10 -50,-10 q-20,-20 -20,-50z M960,320 q60,-10 50,40 q-20,40 -55,50 q-15,-50 5,-90z" fill="#5fae6a"/>
<circle cx="900" cy="300" r="140" fill="none" stroke="{IND}" stroke-width="8"/>
<path d="M240,330 C380,300 520,240 700,170" fill="none" stroke="{GOLD}" stroke-width="14" stroke-dasharray="2 26" stroke-linecap="round"/>
<path d="M680,140 l50,20 l-40,40" fill="none" stroke="{GOLD}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
''')

S["energy-costs"]=("Energy and costs","#ecdfc5",f'''
<path d="M220,560 v-200 l120,-70 v70 l120,-70 v70 l120,-70 v270z" fill="{IND2}"/>
<rect x="500" y="200" width="50" height="160" fill="{IND}"/><circle cx="530" cy="170" r="30" fill="#c8c8c8"/><circle cx="570" cy="130" r="38" fill="#d8d8d8"/><circle cx="620" cy="95" r="44" fill="#e6e6e6"/>
''' + "".join(f'<rect x="{250+k*100}" y="440" width="60" height="50" fill="{GOLD}"/>' for k in range(3)) + f'''
<g stroke="{INK}" stroke-width="8" fill="none" stroke-linejoin="round"><path d="M840,580 L900,160 L960,580"/><path d="M800,230 h200 M820,320 h160 M862,420 h76 M860,330 L940,420 M940,330 L860,420 M870,230 L930,320 M930,230 L870,320"/></g>
<path d="M705,250 l-60,140 h50 l-30,130 l100,-170 h-55 l40,-100z" fill="{GOLD}" stroke="#9c7a12" stroke-width="5" stroke-linejoin="round"/>
<path d="M1060,560 q-50,-40 -30,-100 q10,40 30,40 q0,-60 40,-100 q-10,60 20,90 q20,30 0,70z" fill="{RED}"/>
<rect x="0" y="560" width="1200" height="115" fill="#b9b3a4"/>
''')

S["yarn-fibre"]=("Yarn and fibre","#e9dccf",'' + "".join(
f'<g transform="translate({x},0)"><path d="M-70,560 L-40,200 h80 L70,560z" fill="{c}"/>' + "".join(f'<path d="M{-68+ k*0}{""},{540-k*34} L{68},{520-k*34}" stroke="rgba(255,255,255,.28)" stroke-width="6"/>' for k in range(10)) +
f'<rect x="-14" y="170" width="28" height="40" fill="{TAN}"/><ellipse cx="0" cy="560" rx="80" ry="18" fill="{TAN}"/></g>' for x,c in [(360,RED),(600,IND2),(840,GOLD)]) + f'''
<path d="M360,200 C400,120 520,140 600,200 C680,140 800,120 840,200" fill="none" stroke="{INK}" stroke-width="3"/>
<path d="M900,420 C1000,380 1060,470 1140,430" fill="none" stroke="{GOLD}" stroke-width="5"/>
''')

S["denim"]=("Denim","#d4dceb",'' + "".join(
f'<rect x="{300+o}" y="{y}" width="560" height="70" rx="14" fill="{c}"/><path d="M{318+o},{y+12} h524" stroke="{GOLD}" stroke-width="3" stroke-dasharray="10 8"/><path d="M{318+o},{y+58} h524" stroke="{GOLD}" stroke-width="3" stroke-dasharray="10 8"/>'
for o,y,c in [(0,500,"#1f3d6e"),(20,425,"#2c5490"),(-10,350,"#1a3360"),(15,275,"#3a64a3"),(0,200,"#25467c")]) + f'''
<g transform="translate(900,170) rotate(10)"><path d="M0,0 h160 v150 l-80,50 l-80,-50z" fill="#2c5490" stroke="{GOLD}" stroke-width="4" stroke-dasharray="10 7"/><path d="M30,40 q50,40 100,0" fill="none" stroke="{GOLD}" stroke-width="4" stroke-dasharray="10 7"/><circle cx="12" cy="12" r="8" fill="#b88a3a"/><circle cx="148" cy="12" r="8" fill="#b88a3a"/></g>
''')

S["factory-safety"]=("Factory safety and audits","#ece3c6",f'''
<path d="M260,430 q0,-190 190,-190 q190,0 190,190z" fill="{GOLD}"/><rect x="430" y="220" width="40" height="210" rx="16" fill="#e0b92e"/>
<path d="M210,430 h480 q20,0 20,22 v10 h-520 v-10 q0,-22 20,-22z" fill="#b8901a"/>
<rect x="740" y="160" width="290" height="400" rx="16" fill="{BROWN}"/><rect x="765" y="200" width="240" height="340" rx="6" fill="{CREAM}"/><rect x="830" y="140" width="110" height="46" rx="10" fill="{GREY}"/>
''' + "".join(f'<rect x="785" y="{240+i*70}" width="34" height="34" rx="6" fill="none" stroke="{IND}" stroke-width="5"/><path d="M790,{256+i*70} l10,10 l20,-24" fill="none" stroke="{GREEN2 if i<3 else "none"}" stroke-width="7" stroke-linecap="round"/><rect x="840" y="{248+i*70}" width="{130 if i%2 else 110}" height="16" rx="8" fill="#d8d2c2"/>' for i in range(4)) + f'''
<rect x="200" y="520" width="520" height="40" rx="8" fill="{RED}"/>''' + "".join(f'<path d="M{220+k*70},520 l30,0 l-30,40 h-30z" fill="{CREAM}" opacity=".9"/>' for k in range(1,8)) )

S["agreement"]=("Trade talks and agreements","#dcdcea",f'''
<rect x="380" y="150" width="440" height="420" rx="14" fill="{CREAM}" stroke="#c8c0ad" stroke-width="4"/>
''' + "".join(f'<rect x="430" y="{210+i*44}" width="{340 if i%3 else 260}" height="14" rx="7" fill="#d8d2c2"/>' for i in range(5)) + f'''
<line x1="430" y1="500" x2="580" y2="500" stroke="{INK}" stroke-width="3"/><line x1="620" y1="500" x2="770" y2="500" stroke="{INK}" stroke-width="3"/>
<path d="M440,490 q20,-40 35,-5 q15,30 30,-20 q10,-30 25,10 q10,20 30,-5" fill="none" stroke="{IND}" stroke-width="4"/>
<g transform="rotate(40 700 420)"><rect x="680" y="250" width="40" height="200" rx="14" fill="{RED}"/><rect x="680" y="290" width="40" height="12" fill="{GOLD}"/><path d="M682,450 l18,50 l18,-50z" fill="{INK}"/></g>
<rect x="180" y="200" width="10" height="400" fill="{GREY}"/><path d="M190,205 h140 q-20,45 0,90 h-140z" fill="{IND2}"/>
<rect x="1010" y="200" width="10" height="400" fill="{GREY}"/><path d="M1010,205 h-140 q20,45 0,90 h140z" fill="{GREEN2}"/>
''')

S["finance-banking"]=("Finance and banking","#dfe3d0",f'''
<path d="M260,250 L520,130 L780,250z" fill="{IND}"/><rect x="270" y="250" width="500" height="34" fill="{IND2}"/>
''' + "".join(f'<rect x="{300+k*96}" y="290" width="46" height="210" fill="{CREAM}" stroke="#c8c0ad" stroke-width="3"/>' for k in range(5)) + f'''
<rect x="250" y="500" width="540" height="40" fill="{IND2}"/><rect x="220" y="540" width="600" height="30" fill="{IND}"/>
<circle cx="520" cy="200" r="28" fill="{GOLD}"/>
{coin(930,560,7)}{coin(1050,560,4)}
''')

S["technology"]=("Technology and automation","#d6e4e8",f'''
<rect x="140" y="500" width="920" height="50" rx="25" fill="{INK}"/>''' + "".join(f'<circle cx="{180+k*80}" cy="525" r="14" fill="#5b616e"/>' for k in range(12)) + f'''
<rect x="230" y="440" width="150" height="60" rx="8" fill="{SKY}"/><rect x="430" y="440" width="150" height="60" rx="8" fill="{RED}"/><rect x="630" y="440" width="150" height="60" rx="8" fill="{GOLD}"/>
<rect x="860" y="560" width="160" height="40" rx="8" fill="{IND}"/><rect x="900" y="400" width="80" height="160" rx="20" fill="{IND2}"/>
<circle cx="940" cy="400" r="34" fill="{GOLD}"/>
<path d="M940,400 L800,230" stroke="{IND2}" stroke-width="56" stroke-linecap="round"/><circle cx="800" cy="230" r="30" fill="{GOLD}"/>
<path d="M800,230 L690,330" stroke="{IND2}" stroke-width="44" stroke-linecap="round"/><circle cx="690" cy="330" r="22" fill="{GOLD}"/>
<path d="M670,350 l-30,50 M710,350 l30,50" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>
<g transform="translate(330,200)"><circle r="70" fill="{GREY}"/>''' + "".join(f'<rect x="-14" y="-92" width="28" height="30" rx="4" fill="{GREY}" transform="rotate({a})"/>' for a in range(0,360,45)) + f'<circle r="30" fill="#d6e4e8"/></g>')

S["workers"]=("Garment workers","#ead9cc",
  person(330,560,RED,1.3)+person(600,580,IND2,1.5)+person(870,560,GREEN2,1.3)+person(465,600,GOLD,1.1)+person(735,600,SKY,1.1))

S["trucks-logistics"]=("Logistics","#dde3ea",f'''
<rect x="0" y="540" width="1200" height="135" fill="#7d7f86"/>''' + "".join(f'<rect x="{k*160+20}" y="600" width="90" height="12" fill="{CREAM}"/>' for k in range(8)) + f'''
<rect x="200" y="260" width="560" height="250" rx="6" fill="{RED}"/>''' + "".join(f'<line x1="{230+k*44}" y1="275" x2="{230+k*44}" y2="495" stroke="rgba(0,0,0,.2)" stroke-width="6"/>' for k in range(12)) + f'''
<path d="M780,330 h150 l80,90 v90 h-230z" fill="{IND}"/><path d="M800,345 h120 l60,70 h-180z" fill="#cfe3ef"/>
<rect x="190" y="505" width="830" height="26" rx="6" fill="{INK}"/>
''' + "".join(f'<circle cx="{x}" cy="540" r="44" fill="{INK}"/><circle cx="{x}" cy="540" r="18" fill="{GREY}"/>' for x in (300,420,880)) )

TEMPLATE='''<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;width:1200px;height:675px;overflow:hidden}}</style></head><body>
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675">
<defs><pattern id="w" width="14" height="14" patternUnits="userSpaceOnUse"><path d="M0,7 h14 M7,0 v14" stroke="rgba(0,0,0,.035)" stroke-width="2"/></pattern></defs>
<rect width="1200" height="675" fill="{PAPER}"/><rect width="1200" height="675" fill="url(#w)"/>
<circle cx="600" cy="340" r="300" fill="{tint}"/>
{body}
<g font-family="Inter" font-weight="700" font-size="20"><rect x="24" y="624" width="{lw}" height="34" rx="17" fill="rgba(27,29,34,.78)"/><text x="42" y="647" fill="#fff">T2B illustration · {label}</text></g>
</svg></body></html>'''
os.makedirs(OUT,exist_ok=True)
for k,(label,tint,body) in S.items():
    lw=40+11.5*len("T2B illustration · "+label)
    open(f"{OUT}/{k}.html","w").write(TEMPLATE.format(PAPER=PAPER,tint=tint,body=body,label=label,lw=lw))
print(len(S))
