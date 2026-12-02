exec(open('/home/claude/dlf/thumbs3/make.py').read().split('# 1 Think School')[0])
def cover(p,w,h):
    im=Image.open(p).convert('RGB');r=max(w/im.width,h/im.height);im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    x=(im.width-w)//2;y=(im.height-h)//2;return im.crop((x,y,x+w,y+h))
def sized(txt,font,tw):
    s=100
    while text_img(txt,font,s).width<tw:s+=6
    return text_img(txt,font,s)
def grade(im,dark=.55):
    g=Image.new('L',(W,H));d=ImageDraw.Draw(g)
    for y in range(H):d.line([(0,y),(W,y)],fill=int(255*dark*max(0,1-y/(H*.62))))
    im.paste((8,10,18),(0,0),g);return im
YEL=(255,210,63)
# T1 split: farmland left, city at night right, glowing seam
L=cover('/tmp/wheat.png',W//2+80,H);R=cover('/home/claude/tym/library/stock/dlf-w-gnight.jpg',W//2+80,H)
L=ImageEnhance.Color(L).enhance(1.25);R=ImageEnhance.Contrast(R).enhance(1.15)
a=Image.new('RGB',(W,H));a.paste(L,(0,0));m=Image.new('L',R.size,0);ImageDraw.Draw(m).polygon([(160,0),(R.width,0),(R.width,H),(0,H)],fill=255);a.paste(R,(W//2-80,0),m)
gl=Image.new('L',(W,H));ImageDraw.Draw(gl).line([(W//2+80,0),(W//2-80,H)],fill=255,width=26);gl=gl.filter(ImageFilter.GaussianBlur(18));a.paste(YEL,(0,0),gl)
a=grade(a,.62)
t1=sized('1975: FARMLAND',SANS,1500);t2=sized('2024: ₹190 CRORE',SANS,1900)
paste(a,t1,(W-t1.width)//2,90,(255,255,255),(0,10,24,.7));paste(a,t2,(W-t2.width)//2,90+t1.height-14,YEL,(0,10,24,.7))
mark(a);out(a,'tG_farmland_to_190cr')
# T2: city at night, one huge claim
b=cover('/home/claude/tym/library/stock/dlf-w-gskyline.jpg',W,H);b=ImageEnhance.Contrast(b).enhance(1.12);b=grade(b,.7)
t1=sized('HE BOUGHT A CITY',SANS,2150);t2=sized('ON CREDIT',SANS,1700)
paste(b,t1,(W-t1.width)//2,110,(255,255,255),(0,10,24,.7));paste(b,t2,(W-t2.width)//2,110+t1.height-14,YEL,(0,10,24,.7))
mark(b);out(b,'tH_city_on_credit_night')
s=Image.new('RGB',(1000,2*370),(255,255,255))
for i,n in enumerate(['tG_farmland_to_190cr','tH_city_on_credit_night']):
    t=Image.open(f'{n}.jpg');s.paste(t.resize((640,360)),(0,i*370));s.paste(t.resize((320,180)),(660,i*370+90))
s.save('check6.jpg',quality=90)
