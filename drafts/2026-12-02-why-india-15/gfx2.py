"""Animated graphics for Why India Looks Like This #15 (Delhi four floors): height ruler, 95% stat. Uses gfx.py helpers."""
import sys, math
from gfx import *
from PIL import Image, ImageDraw, ImageFont
RED=(230,59,46)

def ruler(W=1080,H=1920,dur=8.0,tl=3.3,t5=5.0):
    """A house builds up floor by floor next to a ruler: stilt + 4 floors reach the 17.5 m line; a 5th floor pops red with FIRE NOC."""
    def fr(t):
        im=Image.new("RGB",(W,H),OFF); d=ImageDraw.Draw(im)
        d.text((80,250),"DELHI HOUSE WITH STILT PARKING",font=ImageFont.truetype(PM,32),fill=INK)
        base=1400; fh=170; hx0,hx1=270,640
        d.line((60,base,W-60,base),fill=INK,width=6)
        # ruler
        d.line((200,base,200,base-6*fh-40),fill=GREY,width=4)
        for m in range(0,21,5):
            y=base-int(m/17.5*5*fh); d.line((180,y,220,y),fill=GREY,width=4)
            d.text((70,y-44 if m==0 else y-22),f"{m} m",font=font("Inter-SemiBold.otf",34),fill=GREY)
        labels=["Stilt parking","Floor 1","Floor 2","Floor 3","Floor 4"]
        for k in range(5):
            p=ease((t-0.2-k*min(0.55,(tl-0.6)/5))/0.4)
            if p<=0: continue
            y1=base-k*fh; y0=y1-int(fh*p)
            col=(210,216,213) if k==0 else (255,255,255)
            d.rectangle((hx0,y0,hx1,y1),fill=col,outline=INK,width=5)
            if k==0 and p>0.9:
                for cx in (hx0+20,hx1-60): d.rectangle((cx,y0+10,cx+40,y1),fill=INK)
            else:
                for wx in (hx0+45,hx0+205):
                    if p>0.9: d.rectangle((wx,y0+45,wx+130,y0+125),fill=(180,226,214),outline=INK,width=3)
            if p>0.9: d.text((hx1+24,y1-fh//2-24),labels[k],font=font("Inter-SemiBold.otf",36),fill=INK)
        # limit line
        lp=ease((t-tl)/0.6); ly=base-5*fh
        if lp>0:
            d.line((80,ly,80+int((W-160)*lp),ly),fill=YEL,width=10)
            if lp>0.95:
                tf=font("InterDisplay-Black.otf",110); s="17.5 m"
                bb=d.textbbox((0,0),s,font=tf); bw=bb[2]-bb[0]
                d.rounded_rectangle((W-bw-110,ly-165,W-50,ly-25),24,fill=YEL)
                d.text((W-bw-80,ly-165),s,font=tf,fill=INK)
                d.text((W-bw-110,ly-225),"no fire NOC up to",font=font("Inter-SemiBold.otf",36),fill=INK)
        # 5th floor
        p5=ease((t-t5)/0.4)
        if p5>0:
            y1=ly; y0=y1-int(fh*p5)
            d.rectangle((hx0,y0,hx1,y1),fill=(250,214,210),outline=RED,width=6)
            if p5>0.9:
                f2=font("InterDisplay-Black.otf",52); s="FIRE NOC"
                d.text(((hx0+hx1-d.textlength(s,font=f2))/2,y0+70),s,font=f2,fill=RED)
        d.text((80,1425),"Sources: MCD via PTI; ThePrint, 13 May 2026",font=font("Inter-SemiBold.otf",28),fill=GREY)
        return im
    write("ruler",fr,int(dur*30),W,H)

def stat(W=1080,H=1920,dur=7.0):
    dur=max(dur,3)
    def fr(t):
        im=Image.new("RGB",(W,H),OFF); d=ImageDraw.Draw(im)
        d.text((80,330),"DELHI RESIDENTIAL BUILDINGS",font=ImageFont.truetype(PM,32),fill=INK)
        p=ease((t-0.4)/1.4); v=round(95*p)
        tf=font("InterDisplay-Black.otf",300); s=f"{v}%"
        d.text((80,400),"more than",font=font("Inter-SemiBold.otf",48),fill=GREY)
        d.text((80,450),"95%" if p>=1 else s,font=tf,fill=INK)
        # 20 x 5 grid of houses, 95 teal
        for i in range(100):
            r,c=divmod(i,10); x=80+c*92; y=830+r*40
            on=i<v
            d.rounded_rectangle((x,y,x+78,y+34),8,fill=YEL if on else (210,216,213))
        if t>2.2:
            b=ease((t-2.2)/0.5)
            d.text((80,1250),"fall under the limit and",font=font("InterDisplay-ExtraBold.otf",56),fill=tuple(int(255-(255-c)*b) for c in INK))
            d.text((80,1312),"skip the fire check",font=font("InterDisplay-ExtraBold.otf",56),fill=tuple(int(255-(255-c)*b) for c in INK))
        d.text((80,1385),"Source: ThePrint, 13 May 2026",font=font("Inter-SemiBold.otf",28),fill=GREY)
        return im
    write("stat",fr,int(dur*30),W,H)

if __name__=="__main__":
    import json; m=json.load(open("gmeta.json"))
    ruler(dur=m["C"][0]+0.2,tl=max(1.0,m["C"][1]),t5=m["C"][2]+0.3); stat(dur=m["G"][0]+0.2)
