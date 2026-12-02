from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
F="/home/claude/tym/scripts/reel/fonts/"; BL=F+"InterDisplay-Black.otf"; XB=F+"InterDisplay-ExtraBold.otf"
M="/home/claude/tym/library/media"; ST="/home/claude/tym/library/stock"
W,H=1280,720; HI=(255,210,63); TEAL=(40,195,157); INK=(12,14,16)
def cover(p, box=None):
    im=Image.open(p).convert("RGB")
    if box: im=im.crop(box)
    r=max(W/im.width,H/im.height); im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x=(im.width-W)//2; y=(im.height-H)//2; return im.crop((x,y,x+W,y+H))
def txt(d,xy,s,size,fill=(255,255,255),stroke=8,font=BL):
    f=ImageFont.truetype(font,size); d.text(xy,s,font=f,fill=fill,stroke_width=stroke,stroke_fill=INK); return d.textlength(s,font=f)
def block(d,xy,s,size,bg=HI,fg=INK):
    f=ImageFont.truetype(BL,size); tw=d.textlength(s,font=f); x,y=xy
    d.rectangle([x-14,y-4,x+tw+14,y+size*1.08],fill=bg); d.text((x,y-size*0.08),s,font=f,fill=fg); return tw
def mark(im):
    d=ImageDraw.Draw(im); d.rectangle([28,H-58,40,H-28],fill=TEAL); d.text((50,H-62),"TRUEYARDS",font=ImageFont.truetype(XB,30),fill=(255,255,255),stroke_width=3,stroke_fill=INK)
# T1 hero crack
im=cover(f"{M}/dlf-i-thumb-4k.jpg",(0,0,3840*0+0+3840 if False else None) if False else None)
src=Image.open(f"{M}/dlf-i-thumb-4k.jpg"); w,h=src.size; im=cover(f"{M}/dlf-i-thumb-4k.jpg",(int(w*0.08),0,int(w*0.92),int(h*0.82)))
im=ImageEnhance.Contrast(im).enhance(1.12); d=ImageDraw.Draw(im)
txt(d,(48,60),"THE",110); block(d,(48,185),"FARMLAND",118); txt(d,(48,330),"BET",150)
mark(im); im.save("thumbs/t1.jpg",quality=92)
# T2 split then vs now
a=cover(f"{M}/dlf-i-farmland-4k.jpg"); b=cover(f"{ST}/dlf-p-night.jpg")
im=Image.new("RGB",(W,H)); im.paste(a.crop((W//4,0,W//4+W//2,H)),(0,0)); im.paste(b.crop((W//4,0,W//4+W//2,H)),(W//2,0))
d=ImageDraw.Draw(im); d.rectangle([W//2-5,0,W//2+5,H],fill=(255,255,255))
block(d,(40,40),"1980s",80,bg=(255,255,255)); block(d,(W//2+40,40),"TODAY",80,bg=HI)
f=ImageFont.truetype(BL,190); s="HOW?"; tw=d.textlength(s,font=f); d.text(((W-tw)/2,H-300),s,font=f,fill=(255,255,255),stroke_width=12,stroke_fill=INK)
mark(im); im.save("thumbs/t2.jpg",quality=92)
# T3 beret + deeds, 3,500 ACRES ON CREDIT
im=cover(f"{M}/dlf-i-beret-4k.jpg"); im=ImageEnhance.Brightness(im).enhance(0.8); d=ImageDraw.Draw(im)
txt(d,(48,70),"3,500 ACRES",128); block(d,(48,240),"ON CREDIT",120,bg=(214,64,52),fg=(255,255,255))
mark(im); im.save("thumbs/t3.jpg",quality=92)
c=Image.new("RGB",(W,H*3)); [c.paste(Image.open(f"thumbs/t{i}.jpg"),(0,H*(i-1))) for i in (1,2,3)]; c.resize((640,1080)).save("thumbs/contact.jpg")
