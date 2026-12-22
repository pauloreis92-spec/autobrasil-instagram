import sys; sys.argv=['x']
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H=1080,1350
F=lambda w,s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
NAVY=(15,23,42);BLUE=(37,99,235);G=(60,72,92);WH=(255,255,255)
def logo(w):
    l=Image.open('/home/claude/autobrasil-instagram/marca/logo_escuro.png').convert('RGBA'); return l.resize((w,l.height*w//l.width),Image.LANCZOS)
def bg(top,mid,floor,hor):
    a=np.zeros((H,W,3),float); y=np.arange(H)
    for c in range(3): a[:,:,c]=np.where(y<hor,np.interp(y,[0,hor],[top[c],mid[c]]),np.interp(y,[hor,hor+260,H],[floor[c]-10,floor[c],floor[c]]))[:,None]
    im=Image.fromarray(a.astype('uint8'))
    b=np.array(im.filter(ImageFilter.GaussianBlur(40))).astype(float); b+=np.random.default_rng(1).normal(0,1.3,b.shape[:2])[:,:,None]; return Image.fromarray(b.clip(0,255).astype('uint8'))
def car(im,name,w,x,bottom):
    c=Image.open(f'n/{name}.png'); c=c.resize((w,c.height*w//c.width),Image.LANCZOS); y=bottom-c.height
    al=np.array(c.split()[3]); ys=[(i,np.nonzero(al[:,i]>128)[0].max()) for i in range(6,w-6,6) if (al[:,i]>128).any()]
    # sombra: poligono entre a linha de baixo e o centro do carro
    from scipy.spatial import ConvexHull
    p=np.array(ys); h=p[ConvexHull(p).vertices]
    for off,bl,op in ((10,34,.38),(2,9,.55)):
        s=Image.new('L',(W,H),0); d=ImageDraw.Draw(s); d.polygon([(int(a+x),int(b+y+off)) for a,b in h],fill=int(255*op)); s=s.filter(ImageFilter.GaussianBlur(bl)); im.paste((20,24,34),(0,0),s)
    im.paste(c,(x,y),c); return y
def ctext(d,y,t,f,fill): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
def pill(d,x,y,t,f,fill,col,px=30,py=17,outline=None):
    b=f.getbbox(t); w=d.textlength(t,font=f)+2*px; h=f.size+2*py; d.rounded_rectangle((x,y,x+w,y+h),h/2,fill=fill,outline=outline,width=2); d.text((x+px,y+h/2),t,font=f,fill=col,anchor='lm'); return x+w
def strike(d,x,y,t,f,col):
    d.text((x,y),t,font=f,fill=col); w=d.textlength(t,font=f); m=y+f.size*.62; d.line((x-4,m,x+w+4,m),fill=(220,60,50),width=5); return x+w
def base(d,gift=True):
    d.rectangle((0,1262,W,H),fill=BLUE); ctext(d,1284,'Toque e chame no WhatsApp  ·  Lages SC',F('SemiBold',38),WH)

def polo():
    im=bg((226,234,246),(240,244,250),(222,227,235),760); d=ImageDraw.Draw(im)
    f=F('Black',392); w=d.textlength('POLO',font=f); d.text(((W-w)/2,112),'POLO',font=f,fill=BLUE)
    l=logo(170); im.paste(l,(54,44),l); f2=F('Bold',36); t='2020 · IPVA 2026 pago'; pill(d,W-54-d.textlength(t,font=f2)-60,66,t,f2,WH,NAVY)
    car(im,'polo',1036,22,1000); d=ImageDraw.Draw(im)
    x=strike(d,56,1026,'R$ 73.900',F('Medium',42),G); d.text((56,1072),'R$ 69.900',font=F('ExtraBold',106),fill=NAVY)
    d.rounded_rectangle((650,1040,1026,1186),26,fill=NAVY); d.text((838,1080),'baixou',font=F('Medium',36),fill=WH,anchor='mm'); d.text((838,1136),'R$ 4 mil',font=F('ExtraBold',62),fill=WH,anchor='mm')
    ctext(d,1208,'Ar  ·  direção elétrica  ·  rodas de liga leve',F('SemiBold',34),NAVY); base(d); return im
def classic():
    im=bg((250,244,232),(247,240,226),(226,218,204),800); d=ImageDraw.Draw(im)
    l=logo(150); im.paste(l,(54,40),l); f2=F('Bold',36); t='Chevrolet Classic'; pill(d,W-54-d.textlength(t,font=f2)-60,58,t,f2,WH,NAVY)
    f=F('ExtraBold',92); d.text((54,166),'Porta-malas de',font=f,fill=NAVY); d.text((54,262),'sedã. Preço de',font=f,fill=NAVY); d.text((54,358),'popular.',font=f,fill=BLUE)
    car(im,'classic',1036,22,1018); d=ImageDraw.Draw(im)
    strike(d,56,1032,'R$ 33.900',F('Medium',42),G); d.text((56,1078),'R$ 31.900',font=F('ExtraBold',106),fill=NAVY)
    d.text((640,1050),'Direção hidráulica',font=F('Bold',37),fill=NAVY); d.text((640,1104),'Motor 1.0 econômico',font=F('Bold',37),fill=NAVY); d.text((640,1158),'Aceitamos troca',font=F('Bold',37),fill=NAVY); base(d); return im
def celta():
    im=bg((120,168,232),(170,202,242),(176,188,206),800); d=ImageDraw.Draw(im)
    l=logo(150); im.paste(l,(54,40),l); f2=F('Bold',36); t='Celta 2015'; pill(d,W-54-d.textlength(t,font=f2)-60,58,t,f2,WH,NAVY)
    ctext(d,152,'COMPLETO',F('Black',182),WH)
    car(im,'celta',990,46,1010); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,1030,W,1300),0,fill=WH)
    d.text((56,1062),'R$ 34.900',font=F('ExtraBold',106),fill=NAVY); d.text((58,1186),'Aceitamos troca e financiamos',font=F('Medium',34),fill=G)
    for i,t in enumerate(('Ar-condicionado','Direção hidráulica','Vidros e travas elétricas')):
        y=1072+i*56; d.ellipse((634,y+13,650,y+29),fill=BLUE); d.text((666,y),t,font=F('Bold',30),fill=NAVY)
    base(d); return im
fs=[]
for n,fn in (('polo',polo),('classic',classic),('celta',celta)):
    i=fn(); i.save(f'out/AB_{n}_nova_2112.jpg',quality=95,subsampling=0); fs.append(i)
w=Image.new('RGB',(3280,1350),(120,)*3); [w.paste(i,(k*1100,0)) for k,i in enumerate(fs)]; w.resize((2296,945),Image.LANCZOS).save('/tmp/nv.jpg',quality=92)
