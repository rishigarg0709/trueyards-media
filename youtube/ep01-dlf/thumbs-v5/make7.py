exec(open('/home/claude/dlf/thumbs3/make6.py').read().split('# T1 split')[0])
def loadp(n): return cover(f'/home/claude/tym/library/media/{n}.png',W,H)
def side(im,dark=.8):
    g=Image.new('L',(W,H));d=ImageDraw.Draw(g)
    for x in range(W):d.line([(x,0),(x,H)],fill=int(255*dark*max(0,1-x/(W*.62))))
    im.paste((6,8,14),(0,0),g);return im
for name,img,l1,l2,l3 in [('tI_officer','dlf-th-officer','HE BOUGHT','A CITY ON','CREDIT'),('tJ_deed','dlf-th-deed','3,500 ACRES.','HALF ON','CREDIT.')]:
    a=side(ImageEnhance.Contrast(loadp(img)).enhance(1.08))
    y=150
    for i,t in enumerate([l1,l2,l3]):
        m=sized(t,SANS,1250 if i<2 else 1250);col=YEL if i==2 else (255,255,255)
        paste(a,m,110,y,col,(0,10,24,.7));y+=m.height-10
    mark(a);out(a,name)
# face-ready template: city background, text left, cut-out zone right
b=side(ImageEnhance.Contrast(cover('/home/claude/tym/library/stock/dlf-w-gnight.jpg',W,H)).enhance(1.15),.85)
gl=Image.new('L',(W,H));ImageDraw.Draw(gl).ellipse([1500,250,2500,1450],fill=170);gl=gl.filter(ImageFilter.GaussianBlur(160));b.paste(YEL,(0,0),gl)
y=170
for i,t in enumerate(['THE FARMLAND','BILLIONAIRE']):
    m=sized(t,SANS,1300);paste(b,m,110,y,YEL if i else (255,255,255),(0,10,24,.7));y+=m.height-10
mark(b);out(b,'tK_face_template')
g=b.copy();d=ImageDraw.Draw(g);d.rectangle([1550,300,2450,1440],outline=(255,255,255),width=8);d.text((1640,820),'PLACE CUTOUT HERE',font=ImageFont.truetype(SANS,70),fill=(255,255,255));out(g,'tK_face_template_guide')
s=Image.new('RGB',(1000,3*370),(255,255,255))
for i,n in enumerate(['tI_officer','tJ_deed','tK_face_template_guide']):
    t=Image.open(f'{n}.jpg');s.paste(t.resize((640,360)),(0,i*370));s.paste(t.resize((320,180)),(660,i*370+90))
s.save('check7.jpg',quality=90)
