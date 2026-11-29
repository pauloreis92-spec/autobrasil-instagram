import cv2, numpy as np, subprocess, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
E='/home/claude/serie/ep01/'; V=E+'v/'; A=E
W,H,FPS=1080,1920,24
FI='/home/claude/marca/inter_pkg/files/inter-latin-%d-normal.woff'
FC='/tmp/fnt/fontsource-cinzel-5.3.0/files/cinzel-latin-%d-normal.woff'
def font(p,w,s): return ImageFont.truetype(p%w,s)

# ---------- sources
class Vid:
    def __init__(s,f,t0=0):
        cap=cv2.VideoCapture(f); s.fr=[]
        while True:
            ok,x=cap.read()
            if not ok: break
            s.fr.append(x)
        s.t0=t0
    def get(s,t):
        i=min(int(round((s.t0+t)*24)),len(s.fr)-1); return s.fr[i]
class Img:
    def __init__(s,f): s.im=cv2.imread(f)
    def get(s,t): return s.im
def crop(img,c,w):
    h0,w0=img.shape[:2]
    cw=w*w0; ch=cw*16/9
    if ch>h0: ch=h0; cw=ch*9/16
    x=c[0]*w0-cw/2; y=c[1]*h0-ch/2
    x=min(max(x,0),w0-cw); y=min(max(y,0),h0-ch)
    sx=W/cw
    M=np.float32([[sx,0,-x*sx],[0,sx,-y*sx]])
    return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def ease(u): return u*u*(3-2*u)
# segment: (dur, src, c0, w0, c1, w1)
S={}
def seg(d,src,c0=(0.5,0.5),w0=1.0,c1=None,w1=None): return dict(d=d,src=src,c0=c0,w0=w0,c1=c1 or c0,w1=w1 or w0)
v=lambda f,t0=0: Vid(V+f,t0)
i=lambda f: Img(A+f)
t05=i('t05_humor.png'); k4=i('k4b.png'); k6=i('k6b.png'); k7=i('k7b.png')
segs=[
 seg(5.0,i('t01_porta_noite.png'),(0.5,0.45),1.0,(0.5,0.38),0.78),   #0 abertura
 seg(5.0,v('v02_voo.mp4')),                                           #1 voo
 seg(5.0,v('v03_logo.mp4')),                                          #2 totem
 seg(5.0,v('v04_reflexo.mp4')),                                       #3 reflexo
 seg(5.0,v('v05_humor.mp4')),                                         #4 humor
 seg(2.6,t05,(0.24,0.66),0.5,(0.24,0.66),0.44),                       #5 guaxinim close
 seg(2.8,t05,(0.38,0.38),0.5,(0.38,0.37),0.44),                       #6 aguia close
 seg(3.4,v('v06_susto.mp4')),                                         #7 susto
 seg(3.2,i('k3_chave.png'),(0.5,0.5),1.0,(0.45,0.42),0.8),            #8 chave
 seg(2.4,k4,(0.5,0.5),1.0,(0.5,0.5),0.94),                            #9 dupla
 seg(4.7,k4,(0.78,0.36),0.55,(0.78,0.35),0.5),                        #10 aguia
 seg(3.1,k4,(0.28,0.38),0.55,(0.28,0.38),0.5),                        #11 guaxinim
 seg(7.0,i('t09_asa.png'),(0.5,0.62),0.9,(0.55,0.45),0.62),           #12 marca na asa
 seg(4.2,i('k5b.png'),(0.6,0.45),0.9,(0.62,0.4),0.72),                #13 honestidade
 seg(5.0,v('v11_porta.mp4')),                                         #14 porta
 seg(1.9,k6,(0.76,0.46),0.55,(0.76,0.45),0.5),                        #15 aguia ouviu
 seg(1.7,k6,(0.25,0.5),0.55,(0.25,0.5),0.5),                          #16 guaxinim ouvi
 seg(4.6,k6,(0.6,0.45),0.9,(0.6,0.42),0.8),                           #17 maluco
 seg(3.6,v('v12_finalmente.mp4')),                                    #18 porta abre
 seg(2.8,k7,(0.31,0.48),0.42,(0.31,0.47),0.36),                       #19 voltei
 seg(5.6,None),                                                       #20 titulo
 seg(4.6,i('t14_corvo.png'),(0.5,0.55),1.0,(0.62,0.5),0.8),           #21 corvo
]
st=[];t=0
for s in segs: st.append(t); t+=s['d']
TOT=t; print('total',TOT)
# ---------- audio cues (file, seg index, offset, vol)
au=[('a01_aguia_finalmente.mp3',3,0.4,1),('b01_mec_majestade.mp3',4,0.4,1),('b02_aguia_talento.mp3',4,2.6,1),
('b03_mec_ironia.mp3',5,0.15,1),('b04_aguia_ignorar.mp3',6,0.25,1),('a02_aguia_ue.mp3',7,0.5,1),
('a03_mec_quefoi.mp3',9,0.2,1),('a04_aguia_encontrei.mp3',10,0.1,1),('a05_mec_chave.mp3',11,0.15,1),
('b05_mec_marca.mp3',12,0.3,1),('b06_aguia_coincidencia.mp3',12,4.5,1),('a06_aguia_devolve.mp3',13,0.4,1),
('a07_mec_porta.mp3',14,0.7,1),('a08_aguia_ouviu.mp3',15,0.25,1),('a09_mec_ouvi.mp3',16,0.2,1),('a10_aguia_maluco.mp3',17,0.2,1),
('a11_voz_misteriosa.mp3',18,1.1,1.1),('a12_aguia_voltei.mp3',19,0.7,1),('b07_corvo.mp3',21,1.4,1.1),
('v/sfx_asas.mp3',1,0.3,0.55),('v/sfx_asas.mp3',2,0.0,0.4),('v/sfx_carrinho.mp3',4,0.0,0.5),('v/sfx_chave.mp3',7,0.0,0.9),
('v/sfx_porta.mp3',18,-0.2,0.9)]
subs={ 'a01_aguia_finalmente.mp3':'Finalmente… um ambiente à altura da minha inteligência.',
'b01_mec_majestade.mp3':'Bom dia, Vossa Majestade.','b02_aguia_talento.mp3':'Pelo menos alguém aqui reconhece talento.',
'b03_mec_ironia.mp3':'Era ironia.','b04_aguia_ignorar.mp3':'Eu sei. Escolhi ignorar.','a02_aguia_ue.mp3':'Opa! Ué… quem perdeu isso aqui?',
'a03_mec_quefoi.mp3':'Que foi? Perdeu alguma coisa?','a04_aguia_encontrei.mp3':'Não. Encontrei. É diferente. Tente acompanhar.',
'a05_mec_chave.mp3':'Essa chave não é de nenhum carro daqui.','b05_mec_marca.mp3':'Ei… esse desenho é igual àquela marca na tua asa.',
'b06_aguia_coincidencia.mp3':'Coincidência. …Acho.','a06_aguia_devolve.mp3':'Então tem alguém procurando por ela. A gente devolve.',
'a07_mec_porta.mp3':'Peraí… aquela porta tá trancada desde que a loja abriu.','a08_aguia_ouviu.mp3':'Você ouviu isso?','a09_mec_ouvi.mp3':'Ouvi.',
'a10_aguia_maluco.mp3':'Ótimo. Então não tô ficando maluco sozinho.','a11_voz_misteriosa.mp3':'Finalmente… você voltou.',
'a12_aguia_voltei.mp3':'…Voltei?','b07_corvo.mp3':'Ele achou a chave.'}
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',A+f]))
cues=[]
for f,si,off,vol in au:
    cues.append(dict(f=f,t=max(0,st[si]+off),vol=vol,d=dur(f)))
json.dump(dict(cues=cues,tot=TOT),open(E+'build/cues.json','w'))
# ---------- overlay builders
def rgba(): return Image.new('RGBA',(W,H),(0,0,0,0))
def wrap(d,txt,f,maxw):
    words=txt.split();lines=[];cur=''
    for w_ in words:
        tt=(cur+' '+w_).strip()
        if d.textlength(tt,font=f)<=maxw: cur=tt
        else: lines.append(cur);cur=w_
    lines.append(cur);return lines
def sub_img(txt,italic=False):
    im=rgba();d=ImageDraw.Draw(im);f=font(FI,600,50)
    ls=wrap(d,txt,f,880); lh=64; y0=1540-len(ls)*lh//2
    sh=rgba();ds=ImageDraw.Draw(sh)
    for k,l in enumerate(ls):
        w_=d.textlength(l,font=f);x=(W-w_)/2
        ds.text((x,y0+k*lh),l,font=f,fill=(0,0,0,230))
    sh=sh.filter(ImageFilter.GaussianBlur(6))
    im=Image.alpha_composite(sh,im);d=ImageDraw.Draw(im)
    for k,l in enumerate(ls):
        w_=d.textlength(l,font=f);x=(W-w_)/2
        d.text((x,y0+k*lh),l,font=f,fill=(255,255,255,255),stroke_width=2,stroke_fill=(0,0,0,200))
    return np.array(im)
def center_text(lines,y,f,fill=(255,255,255,255),glow=True):
    im=rgba();d=ImageDraw.Draw(im)
    for k,(l,ff,dy) in enumerate(lines):
        w_=d.textlength(l,font=ff);d.text(((W-w_)/2,y+dy),l,font=ff,fill=fill)
    if glow:
        g=im.filter(ImageFilter.GaussianBlur(10));arr=np.array(g);arr[...,:3]=0;arr[...,3]=(arr[...,3]*0.8).astype(np.uint8)
        im=Image.alpha_composite(Image.fromarray(arr),im)
    return np.array(im)
logo=Image.open('/home/claude/autobrasil-instagram/marca/logo.png').convert('RGBA')
def wm():
    im=rgba();lw=170;l=logo.resize((lw,int(lw*logo.height/logo.width)),Image.LANCZOS)
    a=np.array(l);a[...,3]=(a[...,3]*0.72).astype(np.uint8);l=Image.fromarray(a)
    im.alpha_composite(l,(W-lw-48,110));return np.array(im)
def placa():
    im=rgba();d=ImageDraw.Draw(im);x,y,w,h=70,1180,600,150
    d.rounded_rectangle((x,y,x+w,y+h),22,fill=(23,62,140,235),outline=(255,255,255,255),width=6)
    f1=font(FI,700,46);f2=font(FI,500,30)
    d.text((x+34,y+22),'Av. Belizário Ramos',font=f1,fill='white');d.text((x+34,y+86),'Lages · SC',font=f2,fill=(220,230,255))
    sh=im.filter(ImageFilter.GaussianBlur(12));a=np.array(sh);a[...,:3]=0;a[...,3]=(a[...,3]*0.6).astype(np.uint8)
    return np.array(Image.alpha_composite(Image.fromarray(a),im))
def title_card():
    g=np.zeros((H,W,3),np.float32)
    yy=np.linspace(0,1,H)[:,None];xx=np.linspace(-1,1,W)[None,:]
    r=np.sqrt(xx**2+((yy-0.42)*1.6)**2)
    base=np.clip(1-r,0,1)
    g[...,0]=10+40*base; g[...,1]=12+28*base; g[...,2]=20+18*base  # BGR navy-warm
    return g.astype(np.uint8)
def title_layers():
    L=[]
    fA=font(FC,800,150);fB=font(FC,600,52)
    im=rgba();d=ImageDraw.Draw(im)
    t1='A ÁGUIA';w_=d.textlength(t1,font=fA)
    # gold gradient text
    mask=Image.new('L',(W,H),0);ImageDraw.Draw(mask).text(((W-w_)/2,620),t1,font=fA,fill=255)
    grad=np.zeros((H,W,4),np.uint8)
    ys=np.linspace(0,1,H)[:,None]
    c1=np.array([255,226,140]);c2=np.array([196,138,42])
    tt=np.clip((ys-0.32)/0.1,0,1)
    grad[...,:3]=(c1*(1-tt[...,None])+c2*tt[...,None]).astype(np.uint8).repeat(W,1).reshape(H,W,3) if False else (c1*(1-tt)[...,None]+c2*tt[...,None]).astype(np.uint8)*np.ones((1,W,1),np.uint8)
    grad[...,3]=np.array(mask)
    gl=Image.fromarray(grad).filter(ImageFilter.GaussianBlur(14));ga=np.array(gl);ga[...,3]=(ga[...,3]*0.55).astype(np.uint8)
    L.append(np.array(Image.alpha_composite(Image.fromarray(ga),Image.fromarray(grad))))
    sp='  '.join('ALÉM DO HORIZONTE');
    L.append(center_text([('ALÉM DO HORIZONTE',fB,0)],810,fB,fill=(235,225,200,255)))
    lw=330;l=logo.resize((lw,int(lw*logo.height/logo.width)),Image.LANCZOS);im=rgba();im.alpha_composite(l,((W-lw)//2,960));L.append(np.array(im))
    fC=font(FI,400,40);L.append(center_text([('A história está apenas começando…',fC,0)],1250,fC,fill=(230,230,235,255)))
    fD=font(FI,500,32);L.append(center_text([('Auto Brasil  ·  Av. Belizário Ramos, 1540  ·  Lages SC',fD,0)],1690,fD,fill=(190,200,215,255),glow=False))
    return L
SUB={k:sub_img(v_) for k,v_ in subs.items()}
WM=wm(); PL=placa(); TC=title_card(); TL=title_layers()
fO=font(FI,600,58)
OP1=center_text([('Na Auto Brasil existe uma porta',fO,0),('que nunca se abriu.',fO,76)],1380,fO)
OP2=center_text([('Até hoje.',font(FI,700,72),0)],1420,fO)
def comp(fr,ov,a):
    if a<=0: return fr
    al=ov[...,3:4].astype(np.float32)/255*a
    return (fr*(1-al)+ov[...,[2,1,0]]*al).astype(np.uint8) if False else (fr.astype(np.float32)*(1-al)+ov[...,2::-1].astype(np.float32)*al).astype(np.uint8)
def fade(t,a,b,fi=0.3,fo=0.3):
    if t<a or t>b: return 0
    return min(1,(t-a)/fi if fi else 1,(b-t)/fo if fo else 1)
# ---------- render
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
 '-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',E+'build/video_mudo.mp4'],stdin=subprocess.PIPE)
N=int(round(TOT*FPS))
for n in range(N):
    t=n/FPS
    si=max(k for k in range(len(segs)) if st[k]<=t+1e-9); s=segs[si]; lt=t-st[si]; u=ease(min(1,lt/s['d']))
    if s['src'] is None:
        fr=TC.copy()
        for k,(L,a0) in enumerate(zip(TL,[0.3,0.9,1.5,2.4,3.0])):
            fr=comp(fr,L,fade(lt,a0,s['d']-0.25,0.6,0.4))
    else:
        c=(s['c0'][0]+(s['c1'][0]-s['c0'][0])*u, s['c0'][1]+(s['c1'][1]-s['c0'][1])*u); w_=s['w0']+(s['w1']-s['w0'])*u
        fr=crop(s['src'].get(lt),c,w_)
        fr=comp(fr,WM,1.0 if si<21 else fade(lt,0,s['d'],0.01,0.6))
    # global fades
    if t<0.6: fr=(fr*(t/0.6)).astype(np.uint8)
    if si==19 and lt>s['d']-0.35: fr=(fr*max(0,(s['d']-lt)/0.35)).astype(np.uint8)
    if si==21 and lt<0.4: fr=(fr*(lt/0.4)).astype(np.uint8)
    if t>TOT-0.7: fr=(fr*max(0,(TOT-t)/0.7)).astype(np.uint8)
    if si==0:
        fr=comp(fr,OP1,fade(lt,0.7,3.1,0.5,0.4)); fr=comp(fr,OP2,fade(lt,3.4,5.0,0.25,0.15))
    if si==1: fr=comp(fr,PL,fade(lt,1.0,4.6,0.5,0.5))
    for cu in cues:
        if cu['f'] in SUB and cu['t']-0.05<=t<=cu['t']+cu['d']+0.15:
            fr=comp(fr,SUB[cu['f']],fade(t,cu['t']-0.05,cu['t']+cu['d']+0.15,0.12,0.12))
    p.stdin.write(fr.tobytes())
p.stdin.close();p.wait();print('video ok',N)
