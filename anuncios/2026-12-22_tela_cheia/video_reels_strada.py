import cv2,numpy as np,json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS=1080,1920,30
F=lambda w,s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
R='/home/claude/autobrasil-instagram'
def load(k):
    c=cv2.VideoCapture(f's_{k}.mp4');o=[]
    while True:
        ok,f=c.read()
        if not ok: return o
        o.append(f)
def blurbox(f,x0,y0,x1,y1,s):
    x0,y0,x1,y1=[int(v) for v in (max(0,x0),max(0,y0),min(W,x1),min(H,y1))]
    if x1-x0<4 or y1-y0<4: return f
    p=int(s*2); X0,Y0,X1,Y1=max(0,x0-p),max(0,y0-p),min(W,x1+p),min(H,y1+p); r=f[Y0:Y1,X0:X1]
    b=cv2.GaussianBlur(r,(0,0),s); b=cv2.GaussianBlur(b,(0,0),s)
    m=np.zeros(r.shape[:2],np.uint8); cv2.rectangle(m,(x0-X0,y0-Y0),(x1-X0-1,y1-Y0-1),255,-1); m=cv2.GaussianBlur(m,(0,0),max(1.5,s*.35)).astype(np.float32)[...,None]/255
    f=f.copy(); f[Y0:Y1,X0:X1]=(r*(1-m)+b*m).astype(np.uint8); return f
def blurpoly(f,P,s):
    P=np.array(P); p=int(s*2); X0,Y0=np.maximum(0,P.min(0)-p).astype(int); X1,Y1=np.minimum([W,H],P.max(0)+p).astype(int)
    if X1-X0<4: return f
    r=f[Y0:Y1,X0:X1]; b=cv2.GaussianBlur(cv2.GaussianBlur(r,(0,0),s),(0,0),s); m=np.zeros(r.shape[:2],np.uint8)
    cv2.fillPoly(m,[np.round(P-[X0,Y0]).astype(np.int32)],255); m=cv2.GaussianBlur(m,(0,0),max(1.5,s*.22)).astype(np.float32)[...,None]/255
    f=f.copy(); f[Y0:Y1,X0:X1]=(r*(1-m)+b*m).astype(np.uint8); return f
def fix(fr,k):
    if k=='A':
        t=fr[0][880:990,930:1070]; out=[]; dx=dy=0
        for f in fr:
            r=cv2.matchTemplate(f[780:1120,840:1080],t,cv2.TM_CCOEFF_NORMED); _,v,_,p=cv2.minMaxLoc(r); dx,dy=(p[0]+840-930,p[1]+780-880) if v>.6 else (dx,dy)
            out.append(blurbox(f,990+dx,916+dy,1044+dx,946+dy,8))
        return out
    if k in 'DG':
        b=json.load(open(f'p_{k}.json')); n=len(fr); ix=[i for i in range(n) if b[i] and b[i][4]>=200]; out=[]
        # so o bloco continuo em que a placa aparece, com folga nas pontas
        if k=='D': ix=[i for i in ix if i<72]
        else: ix=[i for i in ix if i>=100]
        for i,f in enumerate(fr):
            if ix[0]-16<=i<=ix[-1]+12:
                j=min(ix,key=lambda q:abs(q-i)); x,y,w,h,_=b[j]
                full=[q for q in ix if b[q][0]+b[q][2]<W-6]; g=b[min(full,key=lambda q:abs(q-i))]; gw,gh=g[2],g[3]
                if i<ix[0]: x+=(ix[0]-i)*11
                if i>ix[-1]: x+=(i-ix[-1])*12
                th=gw*(.27 if k=='D' else .30); top=y+h-th if x+w<W-6 else y+h-th; drop=gh-th; ph=gw*((.68 if k=='D' else .80)+(.35 if (x+w>=W-6 or i<ix[0]) and k=='G' else 0)); m=gw*.05
                ml=gw*(.24 if k=='G' else .16)*(1.8 if x+w>=W-6 or i<ix[0] else 1); P=[(x-ml,top-m+ml*drop/gw),(x+gw+m,top-drop-m),(x+gw+m,top-drop+ph+m),(x-ml,top+ph+m+ml*drop/gw)]; f=blurpoly(f,P,max(7,gw*.10))
            out.append(f)
        return out
    return fr
GR=(1-.40*np.clip((740-np.arange(1920))/240,0,1))[:,None,None].astype(np.float32)
def lay(fn,shadow=True):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); fn(ImageDraw.Draw(L),L)
    if shadow:
        a=L.split()[3]; s=a.filter(ImageFilter.GaussianBlur(9)).point(lambda v:min(255,int(v*.95))); s2=a.filter(ImageFilter.GaussianBlur(3)).point(lambda v:int(v*.45))
        S=Image.new('RGBA',(W,H),(8,12,20,0)); S.putalpha(s); S2=Image.new('RGBA',(W,H),(8,12,20,0)); S2.putalpha(s2); L=Image.alpha_composite(Image.alpha_composite(S,S2),L)
    a=np.array(L).astype(np.float32); ys=np.nonzero(a[...,3].max(1))[0]; y0,y1=ys[0],ys[-1]+1; a=a[y0:y1]
    return y0,y1,cv2.cvtColor((a[...,:3]*a[...,3:]/255).astype(np.uint8),cv2.COLOR_RGB2BGR),a[...,3:]/255
def over(f,l,q=1.0):
    if q<=0: return
    y0,y1,c,a=l; r=f[y0:y1]; f[y0:y1]=(r*(1-a*q)+c*np.float32(q)).clip(0,255).astype(np.uint8)
ease=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)))
WH=(255,255,255,255)
def ct(d,y,t,f,fill=WH): d.text((W/2,y),t,font=f,fill=fill,anchor='mm')
def hook(d,L): ct(d,286,'Trabalha a semana.',F('Medium',74)); ct(d,374,'Passeia no sábado.',F('Medium',74))
def dados(d,L):
    ct(d,480,'Strada Adventure 2011',F('Medium',46)); ct(d,570,'R$ 54.900',F('SemiBold',116)); ct(d,660,'cabine estendida  ·  158.000 km',F('Medium',38))
def topo(d,L):
    lg=Image.open(f'{R}/marca/logo.png').convert('RGBA'); w=168; lg=lg.resize((w,lg.height*w//lg.width),Image.LANCZOS); L.alpha_composite(lg,(56,236))
    d.text((W-60,258),'Strada Adventure 2011',font=F('Medium',38),fill=WH,anchor='ra'); d.text((W-60,304),'R$ 54.900',font=F('SemiBold',50),fill=WH,anchor='ra')
def preco(d,L): ct(d,320,'R$ 54.900',F('SemiBold',124)); ct(d,418,'IPVA 2026 pago',F('Medium',46))
sub=lambda t:(lambda d,L: ct(d,1356,t,F('Medium',52)))
def lerp(a,b,u): return a+(b-a)*u
# (trecho, inicio, inverter, zoom ini, zoom fim, centro x,y)
T0=.25
SC=[('A',0,0,1.05,1.09,.50,.55),('B',4.95,0,1,1.03,.5,.5),('C',8.55,0,1,1.03,.5,.5),('D',11.95,1,1,1.03,.5,.6),('F',13.95,0,1,1.02,.5,.5),('G',16.1,0,1,1.03,.5,.55),('H',21.15,0,1,1.03,.5,.55)]
MAIN=24.05; END=3.4; X=.3
SUBS=[('Strada Adventure 1.8',5.3,7.3),('Cabine estendida',7.35,8.65),('Ar-condicionado',8.75,9.6),('Direção hidráulica',9.65,10.85),('Vidros elétricos',10.9,12.0),('Caçamba com capota',12.1,13.35),('Engate',13.4,14.05),('Espaço de sobra atrás dos bancos',14.1,16.05),('Vem ver de perto',21.4,24.05)]
def end():
    A=Image.new('RGB',(W,H),(248,249,251)); d=ImageDraw.Draw(A); lg=Image.open(f'{R}/marca/logo_escuro.png').convert('RGBA'); w=520; lg=lg.resize((w,lg.height*w//lg.width),Image.LANCZOS); A.paste(lg,((W-w)//2,470),lg)
    N=(15,23,42);B=(37,99,235);G=(71,85,105)
    ct(d,1000,'Chama no WhatsApp',F('Medium',72),N); ct(d,1094,'(49) 3225-0065',F('SemiBold',72),B)
    ct(d,1212,'Strada Adventure 2011  ·  R$ 54.900',F('Medium',42),N); ct(d,1276,'Aceitamos troca  ·  Financiamos',F('Regular',40),G); ct(d,1366,'Av. Belizário Ramos, 1540  ·  Lages',F('Regular',38),G)
    return cv2.cvtColor(np.array(A),cv2.COLOR_RGB2BGR)
FR={}
for k,*r in SC:
    q=fix(load(k),k)
    if r[1]: q=q[:70][::-1]
    FR[k]=q
EC=end(); HK,DA,TP,PR=lay(hook),lay(dados),lay(topo),lay(preco); SL=[(lay(sub(t)),a,b) for t,a,b in SUBS]
def scene(i,t):
    k,s,_,z0,z1,cx,cy=SC[i]; fr=FR[k]; e=(SC[i+1][1] if i+1<len(SC) else MAIN)+X; n=min(len(fr)-1,max(0,int(round((t-s)*FPS)))); f=fr[n]; z=lerp(z0,z1,ease((t-s)/(e-s)))
    if abs(z-1)<1e-3: return f.copy()
    return cv2.warpAffine(f,np.float32([[z,0,(1-z)*cx*W],[0,z,(1-z)*cy*H]]),(W,H),flags=cv2.INTER_CUBIC)
def frame(t):
    if t>=MAIN+X: return EC
    i=max(j for j,s in enumerate(SC) if s[1]<=t); f=scene(i,t)
    if i and t-SC[i][1]<X: q=ease((t-SC[i][1])/X); f=cv2.addWeighted(f,q,scene(i-1,t),1-q,0)
    fd=lambda a,b,r=.22: min(ease((t-a)/r),1-ease((t-b)/r))
    a=1-ease((t-4.75)/.3); f[:740]=(f[:740]*(1-(1-GR[:740])*np.float32(a))).astype(np.uint8) if a>0 else f[:740]; over(f,HK,a); over(f,DA,a)
    over(f,TP,ease((t-5.0)/.35)*(1-ease((t-16.0)/.3)+ease((t-21.15)/.3)))
    over(f,PR,fd(16.7,21.0,.3))
    for l,s,e in SL: over(f,l,fd(s,e,.16) if s<=t<=e+.16 else 0)
    if t>MAIN: q=ease((t-MAIN)/X); f=cv2.addWeighted(EC,q,f,1-q,0)
    return f
TOT=MAIN+END
if __name__=='__main__' and sys.argv[1]=='p':
    r=[]
    for k,ii,(y0,y1,x0) in (('D',(6,10,14,22,34,50,69),(1050,1450,280)),('G',(91,93,95,96,97,99,101),(980,1240,780)),('G',(110,120,130,140,150,160,166),(980,1240,640))):
        q=[]
        for i in ii: c=FR[k][i][y0:y1,x0:x0+(800 if k=='D' else 300)]; q.append(cv2.resize(c,(390,int(390*c.shape[0]/c.shape[1])),interpolation=cv2.INTER_AREA))
        r.append(np.hstack(q))
    cv2.imwrite('pp.jpg',np.vstack(r)); sys.exit()
if __name__=='__main__':
    print({k:len(v) for k,v in FR.items()})
    if sys.argv[1]=='s':
        ts=[0,2.5,5.6,8.2,9.2,11.5,12.4,13.6,13.9,14.6,15.9,17.5,19.5,20.8,21.8,23.6,26]
        im=[cv2.resize(frame(t),(405,720),interpolation=cv2.INTER_AREA) for t in ts]; im+=[im[-1]*0]*(18-len(im))
        cv2.imwrite('r1.jpg',np.vstack([np.hstack(im[:6]),np.hstack(im[6:12])])); cv2.imwrite('r2.jpg',np.hstack(im[12:18]))
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','mr.mp4'],stdin=subprocess.PIPE)
        for n in range(int(TOT*FPS)): p.stdin.write(frame(n/FPS).tobytes())
        p.stdin.close(); print(p.wait())
