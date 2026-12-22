from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
import numpy as np
F=lambda w,s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
R='/home/claude/autobrasil-instagram/'; B=R+'fotos/brutas/'; U='/mnt/user-data/uploads/'
C={
'celta':(B+'celta15/IMG_4032.jpg',B+'celta15/IMG_4030.jpg','Celta LT 2015','1.0 flex  ·  4 portas  ·  152.500 km','R$ 34.900',None,'Ar  ·  Direção  ·  Vidros dianteiros  ·  Airbag  ·  ABS','IPVA 2026 pago  ·  Aceitamos troca'),
'classic':(B+'classic14/IMG_4043.jpg',B+'classic14/IMG_4041.jpg','Classic LS 2014','Sedã 1.0 flex  ·  4 portas','R$ 31.900','de R$ 33.900, até 31/12','Direção hidráulica  ·  Airbag  ·  Som  ·  Engate','IPVA 2026 pago  ·  Aceitamos troca'),
'polo':(B+'polo20/IMG_4054.jpg',B+'polo20/IMG_4053.jpg','Polo 1.0 2020','Flex  ·  Manual  ·  76.800 km','R$ 69.900','de R$ 73.900, até 31/12','Ar  ·  Direção elétrica  ·  Vidros  ·  Rodas de liga','IPVA 2026 pago  ·  Aceitamos troca'),
'strada':(B+'strada11/IMG_4006.jpg',B+'strada11/IMG_4003.jpg','Strada Adventure 2011','Cabine estendida  ·  1.8 flex  ·  158.000 km','R$ 54.900',None,'Ar  ·  Direção  ·  Vidros elétricos  ·  Capota  ·  Engate','IPVA 2026 pago  ·  Aceitamos troca'),
'ka':(R+'fotos/estoque/ka12.jpg',R+'fotos/estoque/ka12.jpg','Ford Ka 2012','1.0 flex  ·  2 portas','R$ 21.900','de R$ 22.900, até 31/12','Motor econômico, pronto pro dia a dia','Aceitamos troca  ·  Financiamos')}
BLUR={'ka':[(1084,1212,1130,1252)]}   # placas de outros carros, na escala do original
BLUR2=dict(BLUR); BLUR2.update(polo=[(1280,1160,1310,1186),(960,1092,992,1106)],celta=[(1301,1014,1330,1036),(976,947,1006,960),(1414,950,1442,962)],classic=[(1259,1056,1304,1080),(925,1016,953,1030)],strada=[(1273,1162,1332,1192),(867,1021,895,1033)])
BOT=dict(celta=1370,classic=1370,polo=1392,strada=1370,ka=1452)
def base(p,bl):
    k=ImageOps.exif_transpose(Image.open(p)).convert('RGB')
    for b in bl:
        q=(b[0]-20,b[1]-20,b[2]+20,b[3]+20); r=k.crop(q); m=Image.new('L',r.size,0); ImageDraw.Draw(m).rectangle((20,20,20+b[2]-b[0],20+b[3]-b[1]),fill=255); k.paste(r.filter(ImageFilter.GaussianBlur(9)),q[:2],m.filter(ImageFilter.GaussianBlur(3)))
    return k.resize((1080,1920),Image.LANCZOS)
def grad(im,top,bot):
    y=np.arange(1920); a=np.zeros(1920)
    if top: e,s=top; a=np.maximum(a,s*np.clip((e-y)/260,0,1)**1.0)
    if bot: e,s=bot; a=np.maximum(a,s*np.clip((y-e)/170,0,1))
    a=a*a*(3-2*a) if False else a
    m=Image.fromarray(np.repeat((a*255).astype('uint8')[:,None],1080,1))
    im.paste((12,16,26),(0,0),m)
def T(im,xy,t,f,fill=(255,255,255),anchor=None):
    s=Image.new('L',im.size,0); ImageDraw.Draw(s).text(xy,t,font=f,fill=185,anchor=anchor); im.paste((8,14,28),(0,0),s.filter(ImageFilter.GaussianBlur(9)))
    ImageDraw.Draw(im).text(xy,t,font=f,fill=fill,anchor=anchor)
def logo(im,x,y,w):
    l=Image.open(R+'marca/logo.png').convert('RGBA'); l=l.crop(l.getbbox()); l=l.resize((w,l.height*w//l.width),Image.LANCZOS); n=np.array(l).astype(float); r,g,b_=n[...,0],n[...,1],n[...,2]; q=((b_-r)>40)[...,None]; n[...,:3]=np.where(q,n[...,:3]*.55+np.array([190,222,255])*.45,n[...,:3]); l=Image.fromarray(n.clip(0,255).astype('uint8'),'RGBA'); im.paste(l,(x,y),l)
out=[]
for k,(p1,p2,t,s,p,de,it,z) in C.items():
    a=base(p1,BLUR.get(k,[])); grad(a,(700,.46),None)
    T(a,(540,300),t,F('Light',62),anchor='ma'); T(a,(540,384),p,F('SemiBold',112),anchor='ma')
    if de: T(a,(540,522),de,F('Medium',40),anchor='ma')
    a.save(f'/home/claude/ads2/ST_{k}_foto.jpg',quality=95,subsampling=0)
    b=base(p2,BLUR2.get(k,[])); grad(b,(700,.50),(BOT[k]-105,.60)); y=BOT[k]
    T(b,(70,290),t,F('Medium',64)); T(b,(70,376),s,F('Light',37)); T(b,(64,434),p,F('Bold',128))
    if de: T(b,(70,588),de,F('Medium',40))
    T(b,(70,y),it,F('Regular',36)); T(b,(70,y+58),z,F('SemiBold',36),fill=(147,197,253)); logo(b,868,296,142)
    b.save(f'/home/claude/ads2/ST_{k}_arte.jpg',quality=95,subsampling=0); out+=[a,b]
W=Image.new('RGB',(5*400,2*700),'white')
for i,o in enumerate(out): W.paste(o.resize((390,693),Image.LANCZOS),(i//2*400,i%2*700))
W.save('/home/claude/ads2/_st.jpg',quality=92)
