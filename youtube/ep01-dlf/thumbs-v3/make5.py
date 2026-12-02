exec(open('/home/claude/dlf/thumbs3/make.py').read().split('# 1 Think School')[0])
def sized(txt,font,target_w,squeeze):
    s=100
    while text_img(txt,font,s,squeeze).width<target_w:s+=6
    return text_img(txt,font,s,squeeze)
# Think School credit: headline fills ~85% width, overlaps top of the hero like Think School
a0=load('dlf-th3-credit');a0=ImageEnhance.Contrast(a0).enhance(1.05)
SH=190;a=Image.new('RGB',(W,H));a.paste(a0.crop((0,0,W,H-SH)),(0,SH));band=a0.crop((0,0,W,SH));a.paste(band,(0,0))
eyebrow(a,'TRUEYARDS PRESENTS',W//2,40,(60,55,50),30)
m=sized('THE CITY BUILT',SER,int(W*.76),.90);m2=sized('ON CREDIT',SER,int(W*.70),.90);print(m.size,m2.size)
y=88;paste(a,m,(W-m.width)//2,y,INK,(0,6,10,.25));paste(a,m2,(W-m2.width)//2,y+m.height-10,RED,(0,8,14,.3))
out(a,'tA3_city_on_credit')
for name,l1,l2 in [('tE_farmland_billionaire','The Farmland','Billionaire'),('tF_half_on_credit','3,500 Acres.','Half on Credit.')]:
    b=load('dlf-th3-cart');b=ImageEnhance.Color(b).enhance(1.08)
    m=sized(l1,SANS,1250,.94);m2=sized(l2,SANS,1250,.94)
    if l2=='Half on Credit.':m2=sized(l2,SANS,1300,.94)
    paste(b,m,90,110,(255,255,255),(10,14,22,.6));paste(b,m2,90,110+m.height+6,(255,210,63) if 'Billion' in l2 else (255,255,255),(10,14,22,.6))
    mark(b);out(b,name)
s=Image.new('RGB',(1000,3*370),(255,255,255))
for i,n in enumerate(['tA3_city_on_credit','tE_farmland_billionaire','tF_half_on_credit']):
    t=Image.open(f'/home/claude/dlf/thumbs3/{n}.jpg');s.paste(t.resize((640,360)),(0,i*370));s.paste(t.resize((320,180)),(660,i*370+90))
s.save('/home/claude/dlf/thumbs3/check5.jpg',quality=90)
