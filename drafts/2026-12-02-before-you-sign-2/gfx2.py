"""Animated graphics for Before You Sign #2 (OC vs possession letter)."""
import sys, math
from gfx import write, ease, font, PM, YEL, INK, OFF, GREY, WHITE
from PIL import Image, ImageDraw, ImageFont
RED=(214,69,65); GRN=(40,170,120)
def docs(W=1080,H=1920,dur=4.6,t_oc=2.1):
    def card(d,x,y,w,h,title,rows,col,txtcol):
        d.rounded_rectangle((x,y,x+w,y+h),28,fill=col)
        d.text((x+36,y+40),title[0],font=ImageFont.truetype(PM,30),fill=txtcol)
        d.text((x+36,y+86),title[1],font=font("InterDisplay-Black.otf",60),fill=txtcol)
        for k,(a,b) in enumerate(rows):
            d.text((x+36,y+200+k*120),a,font=ImageFont.truetype(PM,26),fill=txtcol)
            d.text((x+36,y+236+k*120),b,font=font("Inter-SemiBold.otf",40),fill=txtcol)
    def fr(t):
        im=Image.new("RGB",(W,H),OFF); d=ImageDraw.Draw(im)
        d.text((80,300),"TWO PAPERS. ONE MATTERS.",font=ImageFont.truetype(PM,36),fill=INK)
        a=ease(t/0.5); y1=390+int(60*(1-a))
        card(d,80,y1,920,450,("FROM THE BUILDER","Possession letter"),[("SAYS","Come and take your flat"),("DOES NOT PROVE","The flat is legal to live in")],(222,226,224),INK)
        if t>t_oc-0.3:
            b=ease((t-t_oc+0.3)/0.5); y2=880+int(80*(1-b))
            card(d,80,y2,920,450,("FROM THE CITY","Occupancy certificate"),[("ISSUED AFTER","Checks against plan, fire safety"),("PROVES","Fit to live in")],YEL,INK)
            if t>t_oc+0.5:
                d.ellipse((860,y2+30,970,y2+140),fill=INK); d.line((885,y2+88,908,y2+112),fill=YEL,width=12); d.line((908,y2+112,948,y2+58),fill=YEL,width=12)
        return im
    write("docs",fr,int(dur*30),W,H)
def rera(W=1080,H=1920,dur=8.4,t_tl=3.85,t_not=7.1):
    def fr(t):
        im=Image.new("RGB",(W,H),OFF); d=ImageDraw.Draw(im)
        a=ease(t/0.5)
        d.text((80,300),"RERA ACT 2016",font=ImageFont.truetype(PM,36),fill=INK)
        d.text((80,350),"Section 11(4)(b)",font=font("InterDisplay-Black.otf",72),fill=INK)
        d.text((80,450),"The builder must get the OC",font=font("Inter-SemiBold.otf",48),fill=tuple(int(v) for v in (INK if a>0.5 else OFF)))
        d.text((80,512),"and make it available to you.",font=font("Inter-SemiBold.otf",48),fill=tuple(int(v) for v in (INK if a>0.5 else OFF)))
        if t>t_tl-0.2:
            b=ease((t-t_tl+0.2)/1.4)
            d.text((80,660),"Section 19(10)",font=font("InterDisplay-Black.otf",72),fill=INK)
            y=900; x0,x1=150,930; xe=int(x0+(x1-x0)*b)
            d.line((x0,y,xe,y),fill=INK,width=14)
            d.ellipse((x0-34,y-34,x0+34,y+34),fill=YEL,outline=INK,width=6)
            d.text((x0-60,y+60),"OC issued",font=font("InterDisplay-ExtraBold.otf",44),fill=INK)
            if b>0.3:
                lab="2 months"; tf=font("InterDisplay-Black.otf",80)
                d.rounded_rectangle((540-190,y-150,540+190,y-46),20,fill=YEL); d.text((540-d.textlength(lab,font=tf)/2,y-148),lab,font=tf,fill=INK)
            if b>0.95:
                d.polygon([(x1,y-30),(x1+50,y),(x1,y+30)],fill=INK)
                tx="to take possession"; f2=font("InterDisplay-ExtraBold.otf",44); d.text((x1+40-d.textlength(tx,font=f2),y+60),tx,font=f2,fill=INK)
        if t>t_not-0.15:
            c=ease((t-t_not+0.15)/0.4); y=1120
            f3=font("InterDisplay-Black.otf",60); tx="Not from the builder's letter."
            d.text((80,y),tx,font=f3,fill=RED)
        return im
    write("rera",fr,int(dur*30),W,H)
if __name__=="__main__":
    for f in sys.argv[1:]: globals()[f]()
