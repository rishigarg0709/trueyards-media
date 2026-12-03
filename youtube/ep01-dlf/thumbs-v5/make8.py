exec(open('/home/claude/dlf/thumbs3/make6.py').read().split('# T1 split')[0])
BLUE=(16,52,140)
def base(n,zoom=1.035):
    im=Image.open(f'/home/claude/tym/library/media/{n}-4k.jpg').convert('RGB')
    w,h=im.size;cw,ch=int(w/zoom),int(h/zoom);im=im.crop(((w-cw)//2,(h-ch)//2,(w+cw)//2,(h+ch)//2))
    return ImageEnhance.Color(im.resize((W,H),Image.LANCZOS)).enhance(1.08)
def band(im,lines,y0=1500):
    d=ImageDraw.Draw(im);d.rectangle([0,y0,W,H],fill=BLUE)
    y=y0+24
    for t,col in lines:
        m=sized(t,SANS,W-260);mh=int((H-y0-70)/2*0.92);m=m if m.height<mh else m.resize((int(m.width*mh/m.height),mh))
        paste(im,m,(W-m.width)//2,y,col,(0,0,30,.5));y+=m.height-12
    return im
def tag(im):
    d=ImageDraw.Draw(im);d.rectangle([60,58,72,118],fill=(46,204,150));d.text((88,52),'TRUEYARDS',font=ImageFont.truetype(SANS,62),fill=(255,255,255),stroke_width=6,stroke_fill=(20,20,20))
a=band(base('dlf-th-engrave2'),[('FROM SOLDIER',(255,255,255)),('TO BILLIONAIRE',YEL)],int(H*.655))
f=ImageFont.truetype(SANS,118);d=ImageDraw.Draw(a)
for i,(t,c) in enumerate([('₹2 LAKH',(255,255,255)),('CRORE',(255,255,255)),('EMPIRE',YEL)]):
    d.text((1810,170+i*150),t,font=f,fill=c,stroke_width=8,stroke_fill=(20,20,20))
tag(a);out(a,'tL_soldier_to_billionaire')
b=band(base('dlf-th-engrave1'),[('HOW A SOLDIER',(255,255,255)),('BUILT GURUGRAM',YEL)],int(H*.655))
tag(b);out(b,'tM_soldier_built_gurugram')
