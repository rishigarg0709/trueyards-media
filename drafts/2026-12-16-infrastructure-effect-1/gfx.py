"""Animated graphics for Before You Sign #1: loading bars, 1,200 vs 840 squares, follow card. Each writes an mp4 at 30 fps."""
import os, subprocess, math, sys
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/inter/"; PM="/home/claude/trueyards-media/scripts/reel/fonts/IBMPlexMono-Bold.ttf"
def font(n,s): return ImageFont.truetype(F+n,s)
YEL=(255,210,63); INK=(15,26,23); OFF=(244,247,245); TEAL=(40,195,157); GREY=(150,160,156); WHITE=(255,255,255)
ENC="-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30"
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
def write(name, frames_fn, n, w, h):
    d=f"gfx/{name}"; os.makedirs(d,exist_ok=True)
    for i in range(n): frames_fn(i/30).save(f"{d}/{i:04d}.png")
    subprocess.run(f"ffmpeg -y -loglevel error -framerate 30 -i {d}/%04d.png {ENC} gfx/{name}.tmp.mp4 && mv gfx/{name}.tmp.mp4 gfx/{name}.mp4",shell=True,check=True)

def bars(W=1080,H=1920,dur=10.75,delays=(3.3,5.7,9.4)):
    rows=[("Top 7 cities, 2019","31%",31,GREY),("Top 7 cities, early 2025","40%",40,INK),("Mumbai region, 2025","43%",43,YEL)]
    def fr(t):
        im=Image.new("RGB",(W,H),OFF); d=ImageDraw.Draw(im)
        d.text((80,360),"AVERAGE LOADING",font=ImageFont.truetype(PM,34),fill=INK)
        d.text((80,410),"extra area you pay for",font=font("Inter-SemiBold.otf",44),fill=GREY)
        for k,(lab,val,v,col) in enumerate(rows):
            y=600+k*300; p=ease((t-delays[k])/0.7)
            d.text((80,y),lab,font=font("Inter-SemiBold.otf",44),fill=INK)
            bw=int(880*v/45*p); d.rounded_rectangle((80,y+70,80+max(bw,1),y+190),20,fill=col)
            if p>0.05:
                tf=font("InterDisplay-Black.otf",96); num=f"{round(v*p)}%"
                tx=80+bw-d.textlength(num,font=tf)-24 if bw>260 else 80+bw+20
                d.text((tx,y+68),num,font=tf,fill=(INK if col==YEL else WHITE) if bw>260 else INK)
        d.text((80,1450),"Source: Anarock, via Business Standard, Jun 2025",font=font("Inter-SemiBold.otf",28),fill=GREY)
        return im
    write("bars",fr,int(dur*30),W,H)

def squares(W=1080,H=1920,dur=5.24,t0=1.4,td=1.6):
    def fr(t):
        im=Image.new("RGB",(W,H),OFF); d=ImageDraw.Draw(im)
        S=820; x0=(W-S)//2; y0=520
        d.rounded_rectangle((x0,y0,x0+S,y0+S),18,outline=INK,width=8)
        p=ease((t-t0)/td); s=int(S*(1-(1-math.sqrt(840/1200))*p))
        d.rounded_rectangle((x0,y0+S-s,x0+s,y0+S),14,fill=YEL)
        d.text((x0,y0-110),"1,200 sq ft on paper",font=font("InterDisplay-Black.otf",64),fill=INK)
        v=round(1200-(360*p)); tf=font("InterDisplay-Black.otf",120)
        lab=f"{v:,}"; d.text((x0+40,y0+S-150),lab,font=tf,fill=INK)
        d.text((x0+40,y0+S-200),"YOU CAN USE",font=ImageFont.truetype(PM,30),fill=INK)
        if p>0.95:
            d.text((x0,y0+S+50),"at 43% loading",font=font("Inter-SemiBold.otf",44),fill=GREY)
        return im
    write("squares",fr,int(dur*30),W,H)

def follow(W=1080,H=960,dur=4.4,series="Before You Sign",slot="Every morning · 8:30 am",nxt="Next: OC vs possession letter"):
    """Top-half card: logo, profile pill with a Follow button, a tap ripple at 1.2 s, button flips to Following."""
    icon=Image.open("/home/claude/trueyards-media/library/brand/trueyards-icon.png").convert("RGBA")
    def fr(t):
        im=Image.new("RGB",(W,H),(11,15,20)); d=ImageDraw.Draw(im)
        a=ease(t/0.5); cy=int(300+40*(1-a))
        ic=icon.resize((150,150)); im.paste(ic,((W-150)//2-0,cy-150),ic)
        hf=font("InterDisplay-Black.otf",64); hn="trueyards.in"
        d.text(((W-d.textlength(hn,font=hf))/2,cy+30),hn,font=hf,fill=WHITE)
        sf=ImageFont.truetype(PM,28); st=series.upper()
        d.text(((W-d.textlength(st,font=sf))/2,cy+120),st,font=sf,fill=YEL)
        tapped=t>=1.25; bw,bh=430,110; bx,by=(W-bw)//2,cy+190
        sc=1.0-0.06*math.sin(min(1,max(0,(t-1.1)/0.3))*math.pi)
        w2,h2=int(bw*sc),int(bh*sc); bx2,by2=bx+(bw-w2)//2,by+(bh-h2)//2
        if not tapped:
            d.rounded_rectangle((bx2,by2,bx2+w2,by2+h2),28,fill=(0,149,246))
            tx="Follow"; tf=font("InterDisplay-ExtraBold.otf",52); col=WHITE
        else:
            d.rounded_rectangle((bx2,by2,bx2+w2,by2+h2),28,fill=(54,60,66))
            tx="Following  ✓"; tf=font("InterDisplay-ExtraBold.otf",48); col=WHITE
        d.text((bx2+(w2-d.textlength(tx,font=tf))/2,by2+(h2-60)/2),tx,font=tf,fill=col)
        if 1.1<t<1.9:   # tap ripple
            r=int(30+120*ease((t-1.1)/0.8)); al=int(200*(1-(t-1.1)/0.8))
            ov=Image.new("RGBA",(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov); cx,cyy=bx+bw-90,by+bh//2
            od.ellipse((cx-r,cyy-r,cx+r,cyy+r),outline=(255,255,255,al),width=6); od.ellipse((cx-22,cyy-22,cx+22,cyy+22),fill=(255,255,255,min(230,al+40)))
            im.paste(ov,(0,0),ov); d=ImageDraw.Draw(im)
        if t>1.6:
            b=ease((t-1.6)/0.5); f2=font("Inter-SemiBold.otf",40)
            for k,line in enumerate((slot,)+(nxt if isinstance(nxt,tuple) else (nxt,))):
                c=tuple(int(v*b) for v in ((230,233,231) if k==0 else YEL))
                d.text(((W-d.textlength(line,font=f2))/2,by+bh+50+k*58),line,font=f2,fill=c)
        return im
    write("follow",fr,int(dur*30),W,H)

if __name__=="__main__":
    for f in sys.argv[1:]: globals()[f]()
