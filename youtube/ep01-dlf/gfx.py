"""DLF long-form graphics: evidence cards, kinetic type, chapter cards, maps, chart, diagram.
All 1920x1080. TrueYards long-form look: cream paper, ink, teal accent."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, os, math
W, H = 1920, 1080
F = "/home/claude/tym/scripts/reel/fonts/"
BLACK = F + "InterDisplay-Black.otf"; XB = F + "InterDisplay-ExtraBold.otf"; SB = F + "Inter-SemiBold.otf"; MONO = F + "IBMPlexMono-Bold.ttf"
CREAM = (244, 239, 230); INK = (20, 20, 22); TEAL = (40, 195, 157); DEEP = (14, 107, 80); RED = (214, 64, 52); HI = (255, 218, 102)
OUT = "/home/claude/dlf/g"; os.makedirs(OUT, exist_ok=True)

def font(p, s): return ImageFont.truetype(p, s)

def paper(col=CREAM, seed=1):
    random.seed(seed)
    im = Image.new("RGB", (W, H), col)
    n = Image.effect_noise((W, H), 18).convert("L")
    im = Image.blend(im, Image.merge("RGB", (n, n, n)), 0.05)
    return im

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def brand(d, dark=False):
    d.text((80, H - 80), "TRUEYARDS", font=font(XB, 26), fill=(TEAL if not dark else TEAL))

def evidence(name, headline, quote, highlight, source, date=""):
    """Think School style evidence card: headline, a paragraph with one highlighted phrase, source line."""
    im = paper(); d = ImageDraw.Draw(im)
    x0, x1 = 230, W - 230
    fh = font(BLACK, 76); y = 200
    for ln in wrap(d, headline, fh, x1 - x0): d.text((x0, y), ln, font=fh, fill=INK); y += 92
    if date: d.text((x0, y + 18), date, font=font(SB, 30), fill=(90, 90, 90)); y += 60
    y += 50
    fq = font(SB, 54); lines = wrap(d, quote, fq, x1 - x0)
    for ln in lines:
        # highlight the phrase if it falls in this line
        if highlight and highlight in ln:
            a = ln.index(highlight); pre = ln[:a]
            hx = x0 + d.textlength(pre, font=fq); hw = d.textlength(highlight, font=fq)
            d.rectangle([hx - 6, y + 6, hx + hw + 6, y + 70], fill=HI)
        d.text((x0, y), ln, font=fq, fill=INK); y += 82
    d.line([(x0, H - 230), (x1, H - 230)], fill=(200, 194, 184), width=2)
    d.text((x0, H - 208), "Source  ·  " + source, font=font(MONO, 28), fill=(70, 70, 70))
    im.save(f"{OUT}/{name}.png")

def kinetic(name, big, small="", accent=TEAL, dark=True):
    im = Image.new("RGB", (W, H), (12, 14, 16) if dark else CREAM); d = ImageDraw.Draw(im)
    fb = font(BLACK, 150); lines = wrap(d, big, fb, W - 300)
    th = len(lines) * 165 + (90 if small else 0); y = (H - th) // 2
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=fb); d.text(((W - tw) / 2, y), ln, font=fb, fill=accent if i == 0 else ((255, 255, 255) if dark else INK)); y += 165
    if small:
        fs = font(SB, 46); tw = d.textlength(small, font=fs); d.text(((W - tw) / 2, y + 20), small, font=fs, fill=(200, 200, 200) if dark else (60, 60, 60))
    brand(d, dark); im.save(f"{OUT}/{name}.png")

def chapter(name, num, title):
    im = Image.new("RGB", (W, H), (12, 14, 16)); d = ImageDraw.Draw(im)
    d.text((160, 380), f"CHAPTER {num}", font=font(MONO, 44), fill=TEAL)
    d.text((160, 450), title, font=font(BLACK, 140), fill=(255, 255, 255))
    d.rectangle([160, 640, 400, 652], fill=TEAL); brand(d); im.save(f"{OUT}/{name}.png")

def title_card():
    im = Image.new("RGB", (W, H), (12, 14, 16)); d = ImageDraw.Draw(im)
    d.text((160, 300), "How DLF Turned", font=font(BLACK, 130), fill=(255, 255, 255))
    d.text((160, 440), "Farmland Into Gurugram", font=font(BLACK, 130), fill=TEAL)
    chs = ["The Ban", "The Soldier", "The Bet", "The Jeep", "The Spark", "The Jackpot", "The Price"]
    x = 160
    for i, c in enumerate(chs):
        t = f"{i+1}  {c}"; f = font(SB, 34); d.text((x, 680), t, font=f, fill=(190, 190, 190)); x += d.textlength(t, font=f) + 44
    brand(d); im.save(f"{OUT}/title.png")

def lower(name, text):
    """transparent lower-third tag"""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = font(XB, 38); tw = d.textlength(text, font=f)
    d.rectangle([80, 80, 80 + tw + 60, 150], fill=(12, 14, 16, 210)); d.rectangle([80, 80, 92, 150], fill=TEAL)
    d.text((112, 92), text, font=f, fill=(255, 255, 255)); im.save(f"{OUT}/{name}.png")

def label(name, text):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = font(SB, 28); tw = d.textlength(text, font=f)
    d.rectangle([W - tw - 120, 60, W - 80, 104], fill=(0, 0, 0, 150)); d.text((W - tw - 100, 64), text, font=f, fill=(235, 235, 235)); im.save(f"{OUT}/{name}.png")

# ---------- animated (frame sequences) ----------
def frames_dir(name):
    p = f"{OUT}/{name}"; os.makedirs(p, exist_ok=True); return p

def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)

# Schematic map (not to scale): Delhi, Gurgaon, the border. Positions approximate.
DELHI = (1000, 420); GURG = (720, 900); BORDER = [(560, 760), (760, 800), (960, 760), (1160, 800), (1380, 840)]
COLONIES = [("Krishna Nagar", (1190, 380), 1), ("Model Town", (960, 230), 1), ("Rajouri Garden", (820, 420), -1), ("South Extension", (1020, 560), 1),
            ("Kailash Colony", (1110, 620), 1), ("Greater Kailash", (1050, 680), 1), ("Hauz Khas", (900, 650), -1)]

def base_map(d, show_gurg=True):
    d.polygon([(720, 150), (1300, 140), (1380, 840), (1160, 800), (960, 760), (760, 800), (640, 600), (660, 300)], fill=(232, 226, 214), outline=(180, 172, 160))
    d.text((1340, 160), "DELHI", font=font(BLACK, 60), fill=(120, 112, 100))
    if show_gurg: d.text((1180, 930), "HARYANA", font=font(BLACK, 60), fill=(150, 142, 130))
    for i in range(len(BORDER) - 1):
        a, b = BORDER[i], BORDER[i + 1]
        for k in range(0, 20, 2):
            p = (a[0] + (b[0] - a[0]) * k / 20, a[1] + (b[1] - a[1]) * k / 20); q = (a[0] + (b[0] - a[0]) * (k + 1) / 20, a[1] + (b[1] - a[1]) * (k + 1) / 20)
            d.line([p, q], fill=(150, 140, 128), width=4)

def map_colonies(n=420):
    p = frames_dir("map_colonies")
    for i in range(n):
        im = paper(seed=3); d = ImageDraw.Draw(im); base_map(d, False)
        t = i / n
        for j, (nm, (x, y), side) in enumerate(COLONIES):
            s = ease((t - 0.05 - j * 0.11) * 6)
            if s <= 0: continue
            r = 14 * s; d.ellipse([x - r, y - r, x + r, y + r], fill=TEAL)
            f = font(SB, 32); tw = d.textlength(nm, font=f)
            d.text((x + 24 if side > 0 else x - 24 - tw, y - 20), nm, font=f, fill=INK)
        d.text((160, 940), "DLF's early colonies, 1949 to 1950s (positions approximate)", font=font(SB, 30), fill=(90, 90, 90))
        brand(d); im.save(f"{p}/{i:04d}.png")

def map_border(n=150):
    p = frames_dir("map_border")
    for i in range(n):
        im = paper(seed=4); d = ImageDraw.Draw(im); base_map(d, True)
        t = ease(i / n * 1.4)
        x, y = DELHI[0] + (GURG[0] - DELHI[0]) * t, DELHI[1] + (GURG[1] - DELHI[1]) * t
        d.line([DELHI, (x, y)], fill=RED, width=8)
        d.ellipse([DELHI[0] - 14, DELHI[1] - 14, DELHI[0] + 14, DELHI[1] + 14], fill=INK)
        if t > 0.95:
            d.ellipse([GURG[0] - 22, GURG[1] - 22, GURG[0] + 22, GURG[1] + 22], fill=RED)
            d.text((GURG[0] + 34, GURG[1] - 26), "GURGAON", font=font(BLACK, 48), fill=RED)
        d.text((160, 940), "Schematic map, not to scale", font=font(SB, 30), fill=(90, 90, 90))
        brand(d); im.save(f"{p}/{i:04d}.png")

def chart_pop(n=180):
    p = frames_dir("chart_pop")
    data = [("1991", 1.21), ("2001", 2.40), ("2011", 8.87)]
    for i in range(n):
        im = paper(seed=5); d = ImageDraw.Draw(im)
        d.text((160, 110), "Gurgaon city population (lakh)", font=font(BLACK, 64), fill=INK)
        base, maxh = 820, 540
        for j, (yr, v) in enumerate(data):
            s = ease((i / n - j * 0.18) * 2.4); h = maxh * v / 9 * s; x = 420 + j * 420
            d.rectangle([x, base - h, x + 240, base], fill=TEAL if j < 2 else DEEP)
            d.text((x + 70, base + 20), yr, font=font(XB, 44), fill=INK)
            if s > 0.98: d.text((x + 50, base - h - 80), f"{v:.1f}", font=font(BLACK, 64), fill=INK)
        d.line([(360, base), (1600, base)], fill=INK, width=3)
        d.text((160, 940), "Source: Census of India via citypopulation.de", font=font(MONO, 26), fill=(80, 80, 80))
        im.save(f"{p}/{i:04d}.png")

def loan_loop(n=210):
    p = frames_dir("loan_loop")
    nodes = [("FARMER A", (420, 520)), ("DLF", (960, 300)), ("FARMER B", (1500, 520))]
    steps = [((960, 300), (420, 520), "1  DLF pays for the land"), ((420, 520), (960, 300), "2  Farmer lends it back"), ((960, 300), (1500, 520), "3  DLF buys the next plot")]
    for i in range(n):
        im = paper(seed=6); d = ImageDraw.Draw(im)
        t = i / n
        for k, (a, b, txt) in enumerate(steps):
            s = ease((t - k * 0.28) * 3.2)
            if s <= 0: continue
            off = 40 if k == 1 else -10
            ax, ay, bx, by = a[0], a[1] + off, b[0], b[1] + off
            ex, ey = ax + (bx - ax) * s, ay + (by - ay) * s
            col = RED if k == 1 else DEEP
            d.line([(ax, ay), (ex, ey)], fill=col, width=10)
            d.text((160, 740 + k * 58), txt, font=font(XB, 44), fill=col)
        for nm, (x, y) in nodes:
            d.rounded_rectangle([x - 170, y - 60, x + 170, y + 60], 20, fill=INK if nm == "DLF" else (255, 255, 255), outline=INK, width=4)
            f = font(BLACK, 46); tw = d.textlength(nm, font=f); d.text((x - tw / 2, y - 30), nm, font=f, fill=TEAL if nm == "DLF" else INK)
        d.text((160, 940), "As described by KP Singh, Business Standard, 2005", font=font(MONO, 26), fill=(80, 80, 80))
        im.save(f"{p}/{i:04d}.png")

def endcard():
    im = Image.new("RGB", (W, H), (12, 14, 16)); d = ImageDraw.Draw(im)
    d.text((160, 300), "Follow TrueYards", font=font(BLACK, 120), fill=(255, 255, 255))
    d.text((160, 450), "for more such content about real estate", font=font(SB, 48), fill=(200, 200, 200))
    d.rectangle([160, 560, 400, 572], fill=TEAL)
    d.text((160, 620), "NEXT", font=font(MONO, 36), fill=TEAL)
    d.text((160, 670), "Will Jewar Airport Make Noida the Next Gurugram?", font=font(XB, 54), fill=(255, 255, 255))
    d.text((160, 860), "General information, not investment advice. Sources in the description. Illustrations are AI-generated.", font=font(SB, 28), fill=(150, 150, 150))
    im.save(f"{OUT}/endcard.png")

def build_all():
    endcard()
    title_card()
    for i, t in enumerate(["The Ban", "The Soldier", "The Bet", "The Jeep", "The Spark", "The Jackpot", "The Price"], 1): chapter(f"ch{i}", i, t)
    evidence("ev_wild", "Whatever the Odds: The Incredible Story Behind DLF", "It was difficult to imagine anyone ever wanting to invest in a house or flats in the midst of a wilderness so far away from the heart of Delhi.", "in the midst of a wilderness", "KP Singh's memoir, excerpt in Business Standard", "2011")
    evidence("ev_1957", "The Delhi Development Act, 1957", "The passage of Delhi Development Act in 1957 was the first serious challenge to company's growth.", "first serious challenge", "Wikipedia: DLF (company)")
    evidence("ev_1975", "Realty czar KP Singh nearly exited DLF in 1975", "It was January 1975. I picked up my pen to sign a share transfer form. I was about to sell all my shares in DLF.", "about to sell all my shares", "Business Standard / PTI, from his memoir", "15 Nov 2011")
    evidence("ev_act", "The Haryana Development and Regulation of Urban Areas Act, 1975", "An Act to regulate the use of land in order to prevent ill-planned and haphazard urbanization in or around towns in the State of Haryana.", "prevent ill-planned and haphazard urbanization", "Haryana Act No. 8 of 1975, PRS India", "30 Jan 1975")
    evidence("ev_credit", "Building on a dream", "Remarkably, Gurgaon's farmers sold me land on credit. ... We bought 3,500 acres of land in Gurgaon, more than half of it on credit, without one litigation against DLF.", "more than half of it on credit", "KP Singh in Business Standard", "22 Mar 2005")
    evidence("ev_rajiv", "The Gandhi connection", "I decided to be frank and upfront and told him all about the existing land laws and how the odds were stacked up against private developers.", "odds were stacked up against private developers", "KP Singh's memoir, excerpt in Business Standard", "2012")
    evidence("ev_ge", "1996: The world's back office", "GE Capital International Services formally started its operations in Gurgaon in 1997.", "started its operations in Gurgaon in 1997", "Business Today")
    evidence("ev_ipo", "DLF prices IPO at Rs 525, to mop up Rs 9,187.5 crore", "At the issue price, the offering size is Rs 9,187.5 crore.", "Rs 9,187.5 crore", "Business Standard; FinanceAsia", "16 Jun 2007")
    evidence("ev_rich", "DLF's KP Singh is third rupee trillionaire", "India's richest real estate entrepreneur Kushal Pal Singh today became the country's third trillionaire in rupee terms.", "third trillionaire in rupee terms", "Business Standard", "23 Jul 2007")
    evidence("ev_sebi", "SAT quashes SEBI order on DLF", "In October 2014, Sebi had banned DLF and its key officials from accessing the capital markets for three years.", "banned DLF and its key officials", "Business Standard", "13 Mar 2015")
    kinetic("k_3500", "3,500 ACRES", "More than half of it bought on credit")
    kinetic("k_1946", "4 JULY 1946", "Delhi Land and Finance is founded")
    kinetic("k_1957", "1957", "Delhi hands land development to the government")
    kinetic("k_1991", "1991", "India opens its economy")
    kinetic("k_ipo", "₹9,187 CRORE", "India's largest IPO, June 2007")
    kinetic("k_lakhcr", "₹1 LAKH CRORE", "KP Singh's stake, July 2007")
    kinetic("k_lesson", "FOLLOW THE RULES. FOLLOW THE JOBS.", "")
    kinetic("k_door", "DELHI CLOSED THE DOOR.", "Haryana opened a window.")
    for nm, t in [("lt_gurugram", "Gurugram, today"), ("lt_1980s", "Gurgaon, 1980s"), ("lt_1947", "Partition, 1947"), ("lt_cyber", "DLF Cyber City, opened 2003"),
                  ("lt_memoir", "KP Singh's own account, from his memoir"), ("lt_monsoon", "Monsoon")]:
        lower(nm, t)
    label("lbl_illus", "Illustration")
    label("lbl_rep", "Representative footage")
    map_colonies(); map_border(); chart_pop(); loan_loop()

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1: [globals()[a]() for a in sys.argv[1:]]
    else: build_all()
