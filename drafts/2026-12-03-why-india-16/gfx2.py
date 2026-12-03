"""Animated graphics for Why India Looks Like This #16 (black water tanks): 24-hour supply clock. Uses gfx.py helpers."""
import sys, math, json
from gfx import *
from PIL import Image, ImageDraw, ImageFont
NAVY=(12,35,64); CYAN=(79,209,255); DIM=(52,74,104)

def clock(W=1080,H=1920,dur=5.0,t4=1.0):
    """Blueprint 24-hour dial: a cyan 4-hour arc fills (water on), then the other 20 hours grey out (dry)."""
    def fr(t):
        im=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(im)
        for gx in range(0,W,60): d.line((gx,0,gx,H),fill=(20,46,80),width=1)
        for gy in range(0,H,60): d.line((0,gy,W,gy),fill=(20,46,80),width=1)
        d.text((80,300),"CITY WATER SUPPLY, AVERAGE DAY",font=ImageFont.truetype(PM,34),fill=CYAN)
        cx,cy,R=W//2,880,330
        d.ellipse((cx-R,cy-R,cx+R,cy+R),outline=WHITE,width=6)
        for h in range(24):
            a=math.radians(h*15-90); r0=R-(40 if h%6==0 else 22)
            d.line((cx+r0*math.cos(a),cy+r0*math.sin(a),cx+(R-6)*math.cos(a),cy+(R-6)*math.sin(a)),fill=WHITE,width=5 if h%6==0 else 3)
        p=ease((t-t4)/0.8)
        q=ease((t-t4-1.0)/0.8)
        Rr=R-70
        if q>0: d.arc((cx-Rr,cy-Rr,cx+Rr,cy+Rr),-90+60,-90+60+300*q,fill=DIM,width=90)
        if p>0: d.arc((cx-Rr,cy-Rr,cx+Rr,cy+Rr),-90,-90+60*p,fill=CYAN,width=90)
        tf=font("InterDisplay-Black.otf",150)
        if q>0.05:
            s=f"{round(20*q)} h"; d.text((cx-d.textlength(s,font=tf)/2,cy-110),s,font=tf,fill=WHITE)
            s2="no water"; f2=font("Inter-SemiBold.otf",46); d.text((cx-d.textlength(s2,font=f2)/2,cy+60),s2,font=f2,fill=(170,185,205))
        elif p>0.05:
            s=f"{round(4*p)} h"; d.text((cx-d.textlength(s,font=tf)/2,cy-110),s,font=tf,fill=CYAN)
            s2="water on"; f2=font("Inter-SemiBold.otf",46); d.text((cx-d.textlength(s2,font=f2)/2,cy+60),s2,font=f2,fill=(170,185,205))
        if p>0.95:
            b=ease((t-t4-0.8)/0.4)
            if b>0.05: d.rounded_rectangle((140,1290,140+int(800*b),1400),22,fill=CYAN)
            if b>0.9:
                s="avg. 4 hours a day"; f3=font("InterDisplay-Black.otf",76); d.text(((W-d.textlength(s,font=f3))/2,1300),s,font=f3,fill=NAVY)
        d.text((80,1460),"Source: The Conversation via Scroll, Dec 2023; World Bank",font=font("Inter-SemiBold.otf",28),fill=(150,170,195))
        return im
    write("clock",fr,int(dur*30),W,H)

if __name__=="__main__":
    m=json.load(open("gmeta.json")); clock(dur=m["clock"][0]-1.2+0.2,t4=max(0.3,m["clock"][1]-0.8-1.2))
    follow(series="Why India Looks Like This",slot="Every evening · 6 pm",nxt="#17: why drain pipes sit outside",dur=m["follow"][0]+0.3)
