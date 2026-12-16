"""Infrastructure Effect #1 graphics: vertical crops of the Pixabay clips, the capacity timeline (top half), follow card."""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, "."); from gfx import font, ease, write, follow, PM, YEL, INK, WHITE
SV = "/home/claude/trueyards-media/library/stockvideo/"
ENC = "-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30"
def vclip(name, src, ss, dur, fx=0.5, W=1080, H=1920, zoom=1.0):
    """Portrait crop of a landscape clip: scale to height H*zoom, crop W at horizontal focus fx, slow push-in."""
    sh = int(H * zoom)
    vf = (f"scale=-2:{sh},crop={W}:{H}:(iw-{W})*{fx}:(ih-{H})/2,"
          f"zoompan=z='1+0.06*on/{int(dur*30)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30,eq=brightness=0.03:saturation=1.08")
    subprocess.run(f"ffmpeg -y -loglevel error -ss {ss} -i {SV}{src} -t {dur+0.5} -an -vf \"{vf}\" {ENC} gfx/{name}.mp4", shell=True, check=True)

def capacity(W=1080, H=1120, dur=6.0):
    """Top half: three phase bars 12 -> 30 -> 70 million passengers a year."""
    rows = [("PHASE 1 · OPEN JUN 2026", 12, WHITE), ("PHASE 2 · FY31 TO FY32", 30, (150, 160, 156)), ("FULL BUILD · 2040s", 70, YEL)]
    def fr(t):
        im = Image.new("RGB", (W, H), (17, 19, 21)); d = ImageDraw.Draw(im)
        d.text((80, 225), "PASSENGERS A YEAR", font=ImageFont.truetype(PM, 32), fill=YEL)
        for k, (lab, v, col) in enumerate(rows):
            y = 280 + k * 150; p = ease((t - 0.2 - k * 0.9) / 0.7)
            d.text((80, y), lab, font=font("Inter-SemiBold.otf", 34), fill=(225, 228, 226))
            bw = int(900 * v / 70 * p); d.rounded_rectangle((80, y + 48, 80 + max(bw, 1), y + 128), 18, fill=col)
            if p > 0.05:
                tf = font("InterDisplay-Black.otf", 64); num = f"{round(v*p)} mn"
                tx = 80 + bw - d.textlength(num, font=tf) - 20 if bw > 330 else 80 + bw + 20
                d.text((tx, y + 50), num, font=tf, fill=(INK if bw > 330 else WHITE))
        d.text((80, 745), "Phases 2+ planned, not built. Source: YEIDA phasing, via Wikipedia", font=font("Inter-SemiBold.otf", 26), fill=(150, 160, 156))
        return im
    write("capacity", fr, int(dur * 30), W, H)

if __name__ == "__main__":
    for a in sys.argv[1:]:
        if a == "clips":
            vclip("hookland", "ty1216-airport-2.mp4", 1.0, 9, 0.5)
            vclip("hookland2", "ty1216-airport-2.mp4", 6.5, 5, 0.35)
            vclip("takeoff", "ty1216-takeoff-2.mp4", 0.5, 7.4, 0.40, zoom=1.0)
            vclip("terminal", "ty1216-airport-1.mp4", 2.0, 6, 0.55)
            vclip("metro", "ty1216-metro-2.mp4", 1.0, 10, 0.5)
            vclip("emptyland", "ty1216-emptyland-3.mp4", 2.0, 12, 0.45)
            vclip("emptyland2", "ty1216-emptyland-3.mp4", 18.0, 10, 0.6)
        elif a == "capacity": capacity()
        elif a == "follow": follow(series="Infrastructure Effect", nxt="Tomorrow: Property Mythbusters #1")
