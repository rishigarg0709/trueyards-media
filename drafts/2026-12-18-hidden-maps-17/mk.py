s=open('../2026-12-17-hidden-maps-16/build.py').read()
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
cut('"""','import os','"""India\'s Hidden Maps #17 (18 Dec 2026 midday, YouTube Shorts only, D127): One side of this Mumbai field used to be the sea (Oval Maidan).\nhero.py makes the two hero frames; real Unsplash photos, code-drawn schematic maps. Voice Tara. Built from #16. Run: SC=2 python3 build.py"""\n')
cut('M = R +','RAW =','STK = R + "library/stock/%s.jpg"\n')
cut('NUM = [','WORDS = []','NUM = [(("twenty-two",), "22")]\n')
cut('t_mat = wt(','# ---------- images','''t_this = wt("this", 1.5); t_22 = wt("22"); t_east = wt("on", t_22, exact=True); t_high = wt("the", wt("giants"), exact=True); t_raj = wt("the", wt("university"), exact=True)
t_west = wt("on", t_raj, exact=True); t_waves = wt("waves"); t_then = wt("then"); t_hund = wt("hundreds"); t_and = wt("and", t_hund, exact=True); t_facing = wt("facing")
t_so = wt("so", t_facing, exact=True); t_2018 = wt("in", t_so, exact=True); t_send = wt("send"); t_goth = wt("gothic", t_send); t_follow = wt("follow", t_send)
t_rose = wt("rose"); t_about = wt("about", t_so, exact=True)
END = VO + 1.7
A = {k[2:]: v for k, v in list(globals().items()) if k.startswith("t_")}

''')
cut('# real photos (Unsplash)','def clip(','''FULL = "gfx/full.jpg"; SEA = "gfx/seafield.jpg"
RAJ = bright(STK % "2026-12-18-rajabai", "gfx/raj.jpg", 1.15, 1.22, ct=1.06)
GUL = bright(STK % "2026-12-18-gulmohar", "gfx/gul.jpg", 1.05, 1.06) if os.path.exists(STK % "2026-12-18-gulmohar") else RAJ
EROS = bright(STK % "2026-12-18-eros", "gfx/eros.jpg", 1.05, 1.22, box=(806, 0, 2370, 2780)) if os.path.exists(STK % "2026-12-18-eros") else FULL
MD = bright(STK % "marine-drive-golden", "gfx/md.jpg", 1.08, 1.16)
GOTH = bright(FULL, "gfx/goth.jpg", 1.05, 1.03, box=(60, 1500, 1010, 3189))
DECO = bright(FULL, "gfx/deco.jpg", 1.05, 1.03, box=(1130, 1560, 2110, 3302))

''')
cut('# map: Neral','def zoom(','''# schematic map, north up: sea on the west (left), Fort on the east (right)
LAND, LAND2, SEAC, GRASS = (38, 42, 46), (64, 58, 50), (20, 62, 92), (60, 140, 72)
MS = 2
def coast(y): return 452 + 16 * math.sin(y / 90) + 8 * math.sin(y / 37 + 1)
def arc(y): u = (y - 960) / 960; return 150 + 120 * u * u
def map_frame(t, dur, mode, tl=0.0):
    k = SC; im = Image.new("RGB", (W, H), SEAC); d = ImageDraw.Draw(im)
    for r in range(0, 1920, 64):     # moving wave lines
        ph = t * 26 + r * 1.7; pts = [(x * k, (r + 7 * math.sin((x + ph) / 34)) * k) for x in range(0, 620, 8)]; d.line(pts, fill=(34, 84, 118), width=3 * k)
    ys = list(range(0, 1921, 12))
    fill = {"sea": 0, "fill": ease(t / (dur * 0.6)) if dur else 0}.get(mode, 1)
    if fill > 0:
        e = [(coast(y) - (coast(y) - arc(y)) * fill) for y in ys]
        d.polygon([(x * k, y * k) for x, y in zip(e, ys)] + [(coast(y) * k + 4, y * k) for y in reversed(ys)], fill=LAND2)
        d.line([(x * k, y * k) for x, y in zip(e, ys)], fill=RED, width=10 * k, joint="curve")
    d.polygon([(coast(y) * k, y * k) for y in ys] + [(W, H), (W, 0)], fill=LAND)
    if fill <= 0: d.line([(coast(y) * k, y * k) for y in ys], fill=(232, 238, 240), width=8 * k, joint="curve")
    else: d.line([(coast(y) * k, y * k) for y in ys], fill=(120, 124, 126), width=3 * k)
    for y in range(140, 1900, 120): d.line((800 * k, y * k, W, (y + 30) * k), fill=(52, 57, 62), width=5 * k)
    for x in (960, 1040): d.line((x * k, 0, (x + 20) * k, H), fill=(52, 57, 62), width=5 * k)
    ox0, oy0, ox1, oy1 = 505, 650, 725, 1110
    g = 1 + 0.05 * math.sin(t * 3) if mode == "field" else 1
    if mode == "field":
        w = int((10 + 8 * (0.5 + 0.5 * math.sin(t * 5)))); d.rounded_rectangle(((ox0 - w) * k, (oy0 - w) * k, (ox1 + w) * k, (oy1 + w) * k), 100 * k, fill=RED)
    d.rounded_rectangle((ox0 * k, oy0 * k, ox1 * k, oy1 * k), 90 * k, fill=GRASS)
    for q in range(6): d.line(((ox0 + 20) * k, (oy0 + 60 + q * 68) * k, (ox1 - 20) * k, (oy0 + 60 + q * 68) * k), fill=(70, 154, 82), width=14 * k)
    for q in range(4): d.rectangle((765 * k, (665 + q * 115) * k, 850 * k, (745 + q * 115) * k), fill=(196, 154, 104))
    f = FM(30)
    def lab(x, y, s, col=WHITE, ff=f): d.text((x * k - d.textlength(s, font=ff) / 2, y * k), s, font=ff, fill=col)
    lab(615, 800, "OVAL"); lab(615, 840, "MAIDAN"); lab(925, 1128, "GOTHIC SIDE", (226, 190, 142))
    if fill < 0.5: lab(215, 800, "ARABIAN", (170, 208, 230)); lab(215, 845, "SEA", (170, 208, 230))
    elif fill > 0.9: lab(330, 800, "NEW", (255, 190, 180)); lab(330, 845, "LAND", (255, 190, 180))
    d.text((60 * k, 1500 * k), "N \\u2191   SCHEMATIC, NOT TO SCALE", font=FM(22), fill=(200, 206, 210))
    return im

''')
i=s.index('DOC_BG = blurbg'); j=s.index('# ---------- follow card'); s=s[:i]+'''def split_frame(t, dur, q=False):
    im = Image.new("RGB", (W, H), INK); z = 1 + 0.05 * t / max(dur, .1); a = ease(t / 0.35)
    for n, (src, side) in enumerate(((SPL, -1), (SPR, 1))):
        w2, h2 = int(W / 2 / z), int(H / z); p = src.crop(((W // 2 - w2) // 2, (H - h2) // 2, (W // 2 + w2) // 2, (H + h2) // 2)).resize((W // 2, H), Image.BILINEAR)
        im.paste(p, (n * W // 2, int(side * (1 - a) * 260 * SC)))
    d = ImageDraw.Draw(im); d.rectangle((W // 2 - 5 * SC, 0, W // 2 + 5 * SC, H), fill=WHITE)
    for n, (l1, l2) in enumerate((("GOTHIC", "1870s"), ("ART DECO", "1930s"))):
        f, f2 = FX(64), FM(40); cx = W // 4 + n * W // 2
        shadow_text(d, (cx - d.textlength(l1, font=f) / 2, 560 * SC), l1, f, WHITE); shadow_text(d, (cx - d.textlength(l2, font=f2) / 2, 640 * SC), l2, f2, WHITE, 2)
    if q:
        r = 74 * SC; cy = 900 * SC; d.ellipse((W // 2 - r, cy - r, W // 2 + r, cy + r), fill=RED); f = FB(64); d.text((W / 2 - d.textlength("OR", font=f) / 2, cy - 40 * SC), "OR", font=f, fill=WHITE)
    return im
SPL = fit(RAJ, W // 2, H, (0.5, 0.35), 1.25); SPR = fit(DECO, W // 2, H, (0.62, 0.5), 1.0)

'''+s[j:]
s=s.replace('BG_END = fit(RAIN, W, H, (0.5, 0.5), 1.0)','BG_END = fit(MD, W, H, (0.5, 0.5), 1.0)')
s=s.replace('NEXT = ("Next: the Mumbai ground", "that was once the sea")','NEXT = ("Next: why big Indian cities", "have garbage mountains")')
cut('S = []\n','# ---------- overlays','''S = []
S.append(vis("a1", 0, t_this, SEA, 1.0, 1.08, px=0.5, py=0.75))
S.append(vis("a2", t_this, t_22, FULL, 1.10, 1.02, px=0.5, py=0.75))
S.append(frames("a3", t_22, t_east, lambda t: map_frame(t, t_east - t_22, "field" )))
S.append(vis("b1", t_east, t_high, GUL, 1.0, 1.08, px=0.5, py=0.4))
S.append(vis("b2", t_high, t_raj, GOTH, 1.0, 1.08, px=0.4, py=0.6))
S.append(vis("b3", t_raj, t_west, RAJ, 1.22, 1.06, px=0.5, py=0.12))
S.append(frames("c1", t_west, t_waves, lambda t: map_frame(t, 0, "sea")))
S.append(vis("c2", t_waves, t_then, STK % "2026-12-18-marinelines", 1.0, 1.08, px=0.3, py=0.8, focus=(0.35, 0.5)))
S.append(frames("d1", t_then, t_and, lambda t: map_frame(t, t_and - t_then, "fill")))
S.append(vis("d2", t_and, t_facing, EROS, 1.0, 1.08, px=0.5, py=0.4))
S.append(vis("d3", t_facing, t_so, DECO, 1.08, 1.0, px=0.6, py=0.6))
S.append(frames("e1", t_so, t_2018, lambda t: split_frame(t, t_2018 - t_so)))
S.append(vis("f1", t_2018, t_send, FULL, 1.0, 1.08, px=0.35, py=0.7))
S.append(vis("g1", t_send, t_goth, MD, 1.0, 1.07, px=0.6, py=0.5, focus=(0.75, 0.5)))
S.append(frames("g2", t_goth, t_follow, lambda t: split_frame(t, t_follow - t_goth, True)))
S.append(frames("k1", t_follow, END, follow_frame))

''')
s=s.replace('#16"','#17"').replace('add(im, "hook", 0, t_mat - 0.02)','add(im, "hook", 0, t_this - 0.02)')
s=s.replace('hook(); tag("tag", 0, t_mat - 0.02)','hook(); tag("tag", 0, t_this - 0.02)')
s=s.replace('("In this town,", "driving a car is")','("One side of this", "Mumbai field was")').replace('"illegal."','"the sea."')
cut('PH = "Math','# captions: one','''PH = "Photo: Unsplash, %s"
chapter("01", "The field", t_this, t_west - 0.02)
chapter("02", "The sea", t_west, t_and - 0.02)
chapter("03", "The new side", t_and, t_send - 0.02)
smallcaps("i0", "Illustration", 0, t_this - 0.02, 1560)
label("l1", "OVAL MAIDAN, MUMBAI", t_this, t_22 - 0.02, 330, 66); smallcaps("i1", "Illustration", t_this, t_22 - 0.02, 1560)
label("l2", "22 ACRES", t_22, t_east - 0.02, 330, 90)
year("y1870", "1870s", t_east, t_high - 0.02, "VICTORIAN GOTHIC")
smallcaps("p1", PH % ("jaikishan patel" if GUL != RAJ else "Rishu Bhosale"), t_east, t_high - 0.02, 1620)
smallcaps("i2", "Illustration", t_high, t_raj - 0.02, 1620)
smallcaps("p2", "Rajabai Clock Tower  \\u00b7  " + PH % "Rishu Bhosale", t_raj, t_west - 0.02, 1620)
smallcaps("s1", "Source: National Herald, 14 Apr 2024", t_west, t_waves - 0.02, 1620)
smallcaps("p3", "Marine Lines today  \\u00b7  " + PH % "Ayush Kamath", t_waves, t_then - 0.02, 1620)
year("y1920", "1920s", t_then, t_hund - 0.02, "BACKBAY RECLAMATION", 250)
label("l3", "HUNDREDS OF ACRES", t_hund, t_and - 0.02, 330, 66)
smallcaps("s2", "Source: UNESCO / ICOMOS evaluation, 2018", t_then, t_and - 0.02, 1620)
year("y1930", "1930s", t_and, t_facing - 0.02, "ART DECO")
smallcaps("p4", "Eros Cinema  \\u00b7  " + PH % "Aditya Menon" if EROS != FULL else "Illustration", t_and, t_facing - 0.02, 1620)
smallcaps("i3", "Illustration", t_facing, t_so - 0.02, 1620)
label("l4", "~60 YEARS APART", t_about, t_2018 - 0.02, 330, 76)
year("y2018", "2018", t_2018, t_send - 0.02, "UNESCO WORLD HERITAGE SITE")
smallcaps("s3", "UNESCO, 42nd session  \\u00b7  Illustration", t_2018, t_send - 0.02, 1620)
smallcaps("s9", "Sources: UNESCO/ICOMOS 2018; National Herald 2024; Wikipedia", t_send, t_goth - 0.02, 1640, 19)

''')
cut('def skip(t)','for pi, ph','''def skip(t): return t < t_this - 0.05 or t >= t_follow - 0.05
KEY = {"churchgate", "gothic", "court", "university", "rajabai", "sea", "waves", "bay", "eras", "unesco", "marine"}
''')
open('build.py','w').write(s)
