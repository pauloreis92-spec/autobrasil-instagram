import sys; sys.path[:0]=['/home/claude','/home/claude/strada']
import cv2,numpy as np,json,subprocess,os,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
import hbtrack as HB
W,H,FPS=1080,1920,30; R='/home/claude/autobrasil-instagram'; U='/mnt/user-data/uploads/'
F=lambda w,s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
WH=(255,255,255,255); T0=.4; X=.3; END=3.4
# cena: (fonte, frase falada que a inicia, quadro inicial da fonte, zoom0, zoom1, cx, cy)
C={'polo':dict(nome='Polo 1.0 2020',preco='R$ 69.900',hook=('Baixou R$ 4 mil.','E o IPVA está pago.'),sub='Flex  ·  Manual  ·  76.800 km',extra='IPVA 2026 pago  ·  até 31/12',de='R$ 73.900',dy=44,fim='Polo 1.0 2020  ·  R$ 69.900 até 31/12',
  trilha='trilha3_premium_eletronica.mp3',vin='vinheta_A_voa_com_a_gente.mp3',plate0=250,pc='baixou',
  sc=[('A',None,0,1.0,1.05,.5,.55),('V','baixou',22,1,1.03,.5,.55),('ed2d86a9','Ar-condicionado',0,1.3,1.36,.4,.38),('V','rodas',166,1,1.03,.5,.55)],
  subs=[('Ar-condicionado','Ar-condicionado,',0),('Direção elétrica','direção','elétrica'),('Rodas de liga leve','rodas','leve.'),('Vem ver de perto','Chama','perto!')]),
 'ka':dict(nome='Ford Ka 2012',preco='R$ 21.900',hook=('Carro por R$ 21.900?','Tem, sim.'),sub='1.0 flex  ·  2 portas',extra='de R$ 22.900  ·  até 31/12',de=None,dy=72,do=36,fim='Ford Ka 2012  ·  R$ 21.900 até 31/12',
  trilha='trilha5_familia_alegre.mp3',vin='vinheta_D_meninas_refrao.mp3',plate0=300,pc='Aceitamos',sc=[('A',None,0,1.04,1.08,.5,.5),('V','Ford',6,1,1.03,.5,.5),('V','econômico',131,1,1.02,.5,.5),('V','Aceitamos',217,1,1.03,.5,.55),('A','Chama',30,1.04,1.08,.5,.5)],
  subs=[('Ford Ka 2012','Ford','2012,'),('Econômico','econômico',0),('Pronto pro dia a dia','pronto','dia.'),('Vem ver de perto','Chama','perto!')]),
 'celta':dict(nome='Celta LT 2015',preco='R$ 34.900',hook=('Completo.','E cabe no bolso.'),sub='1.0 flex  ·  4 portas  ·  152.500 km',extra='IPVA 2026 pago',de=None,fim='Celta LT 2015  ·  R$ 34.900',
  trilha='trilha1_pop_animado.mp3',vin='vinheta_D_meninas_refrao.mp3',plate0=280,
  pc='Por',sc=[('A',None,0,1.04,1.08,.5,.55),('eccddaae','Ar-condicionado',0,1.46,1.52,.42,.38),('V','vidros',8,1,1.03,.5,.5),('V','Por',222,1,1.03,.5,.55),('V','Chama',88,1,1.03,.5,.55)],
  subs=[('Ar-condicionado','ar-condicionado,',0),('Direção hidráulica','direção','hidráulica,'),('Vidros elétricos na frente e travas','vidros','elétricas.'),('Vem ver de perto','Chama','perto!')]),
 'classic':dict(nome='Classic LS 2014',preco='R$ 31.900',hook=('Espaço de sedã.','Preço de popular.'),sub='1.0 flex  ·  4 portas',extra='IPVA 2026 pago  ·  até 31/12',de='R$ 33.900',fim='Classic LS 2014  ·  R$ 31.900 até 31/12',
  trilha='trilha2_brasil_leve.mp3',vin='vinheta_A_voa_com_a_gente.mp3',plate0=325,
  pc='dois',sc=[('A',None,0,1.04,1.08,.5,.55),('V','Classic',262,1,1.03,.5,.5),('3d941f12','direção',0,1.36,1.42,.45,.42),('V','dois',172,1,1.03,.5,.55),('A','Chama',52,1.04,1.08,.5,.55)],
  subs=[('Classic LS 2014','Classic','2014,'),('Porta-malas grande','porta-malas','grande'),('Direção hidráulica','direção','hidráulica.'),('Vem ver de perto','Chama','perto!')])}
def poly(f,P,s):
    P=np.array(P); p=int(s*2); X0,Y0=np.maximum(0,P.min(0)-p).astype(int); X1,Y1=np.minimum([W,H],P.max(0)+p).astype(int)
    if X1-X0<4 or Y1-Y0<4: return f
    r=f[Y0:Y1,X0:X1]; b=cv2.GaussianBlur(cv2.GaussianBlur(r,(0,0),s),(0,0),s); m=np.zeros(r.shape[:2],np.uint8); cv2.fillPoly(m,[np.round(P-[X0,Y0]).astype(np.int32)],255); m=cv2.GaussianBlur(m,(0,0),max(1.5,s*.22)).astype(np.float32)[...,None]/255
    f=f.copy(); f[Y0:Y1,X0:X1]=(r*(1-m)+b*m).astype(np.uint8); return f
PK=np.array([[236,240,248,60,105],[244,230,248,62,105],[250,222,250,62,111],[256,220,255,58,112],[262,220,261,64,115],[268,220,270,67,120],[274,230,285,72,126],[280,232,294,75,128],[286,232,299,79,133],[292,232,302,84,140],[298,234,310,88,142],[304,242,320,93,148],[309,248,328,97,153]],float)
def plates(fr,car):
    if car=='polo':
        o=[]
        for i,f in enumerate(fr):
            if i<236: o.append(f); continue
            x0,x1,y0,y1=[np.interp(i,PK[:,0],PK[:,k])/.75 for k in (1,2,3,4)]; x0+=480;x1+=480;y0+=900;y1+=900; e=max(0,1-max(0,i-250)/14); x1-=7*e; w=x1-x0; d=min(w*.27,(y1-y0)*.4); m=5-3*e
            o.append(poly(f,[(x0-m,y0+d-m),(x1+m,y0-m),(x1+m,y1-d+m),(x0-m,y1+m)],max(7,w*.11)))
        return o
    b=json.load(open(f'/home/claude/{car}/p.json')); p0=C[car]['plate0']; ix=[i for i in range(len(fr)) if i>=p0 and b[i] and b[i][4]>=400]; full=[i for i in ix if b[i][0]+b[i][2]<W-6]
    first=full[0]; out=[]
    for i,f in enumerate(fr):
        if car=='celta' and i<290:
            if i<268: out.append(f); continue
            x1=np.interp(i,[264,274,287,290],[800,804,848,862]); dy=np.interp(i,[274,290],[0,14]); out.append(poly(f,[(760,952+dy),(x1,926+dy),(x1,1050+dy),(760,1068+dy)],11)); continue
        if i<first-22: out.append(f); continue
        j=min(full,key=lambda q:abs(q-i)); x,y,w,h,_=b[j]
        if i<first:
            v=(b[first+6][0]-b[first][0])/6 if first+6 in full else -8; x-=v*(first-i)*.45
        th=w*.24; drop=max(0,h-th); up=drop  # tarja sobe da esquerda p/ direita
        m=w*.09; ph=max(w*.68,{'celta':66,'classic':78}[car]); ml=m*(3.2 if i<first+8 else 1.3); P=[(x-ml,y+h-th-m),(x+w+m,y-m),(x+w+m,y+ph+m),(x-ml,y+h-th+ph+m)]; out.append(poly(f,P,max(7,w*.1)))
    return out
GR=(1-.40*np.clip((740-np.arange(1920))/240,0,1))[:,None,None].astype(np.float32)
def lay(fn):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); fn(ImageDraw.Draw(L),L); a=L.split()[3]
    S=Image.new('RGBA',(W,H),(8,12,20,0)); S.putalpha(a.filter(ImageFilter.GaussianBlur(9)).point(lambda v:min(255,int(v*.98)))); S2=Image.new('RGBA',(W,H),(8,12,20,0)); S2.putalpha(a.filter(ImageFilter.GaussianBlur(3)).point(lambda v:int(v*.5))); L=Image.alpha_composite(Image.alpha_composite(S,S2),L)
    a=np.array(L).astype(np.float32); ys=np.nonzero(a[...,3].max(1))[0]; y0,y1=ys[0],ys[-1]+1; a=a[y0:y1]; return y0,y1,cv2.cvtColor((a[...,:3]*a[...,3:]/255).astype(np.uint8),cv2.COLOR_RGB2BGR),a[...,3:]/255
def over(f,l,q=1.0):
    if q<=0: return
    y0,y1,c,a=l; r=f[y0:y1]; f[y0:y1]=(r*(1-a*np.float32(q))+c*np.float32(q)).clip(0,255).astype(np.uint8)
def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
def ct(d,y,t,f,fill=WH): d.text((W/2,y),t,font=f,fill=fill,anchor='mm')
def words(car):
    w=json.load(open(f'{car}_w.json')); return [x for x in w if not x['text'].startswith('[') ]
def main(car,mode):
    c=C[car]; ws=words(car)
    def at(t,frm=0):
        for i in range(frm,len(ws)):
            if ws[i]['text'].strip('.,!?').lower()==t.strip('.,!?').lower(): return i
        raise KeyError(t)
    ND=ws[-1]['end']; MAIN=T0+ND+.55
    SC=[]
    for s in c['sc']: SC.append((s[0],0 if s[1] is None else ws[at(s[1])]['start']+T0-.2)+tuple(s[2:]))
    subs=[]; k=0
    for t,a,b in c['subs']:
        i=at(a,k); j=i if b==0 else at(b,i); subs.append((t,ws[i]['start']+T0,ws[j]['end']+T0-.05)); k=j
    A=HB.load(f'/home/claude/{car}/A.mp4'); V=HB.load(f'/home/claude/{car}/V.mp4'); PH={}
    if car!='ka': A,_=HB.track(A,car); V=plates(V,car)
    for s in SC:
        if s[0] not in 'AV': PH[s[0]]=cv2.resize(cv2.cvtColor(np.array(ImageOps.exif_transpose(Image.open(U+s[0]+'-image.jpg')).convert('RGB')),cv2.COLOR_RGB2BGR),(1449,2576))
    if car=='polo':
        g=np.repeat(np.clip(1-.42*np.clip((900-np.arange(2576))/500,0,1),0,1)[:,None],1449,1).astype(np.float32)[...,None]
        for k in PH: PH[k]=(PH[k]*g).astype(np.uint8)
    ends=[s[1] for s in SC[1:]]+[MAIN]
    for s,e in zip(SC,ends): print(s[0],round(s[1],2),round(e,2),'quadros',s[2],s[2]+int((e+X-s[1])*30),'de',{'A':len(A),'V':len(V)}.get(s[0],'foto'))
    def hook(d,L): ct(d,292,c['hook'][0],F('Medium',74)); ct(d,380,c['hook'][1],F('Medium',74))
    def dados(d,L):
        ct(d,490,c['nome'],F('Medium',46)); ct(d,580,c['preco'],F('SemiBold',116)); ct(d,672,c['sub'],F('Medium',38))
    def topo(d,L):
        lg=Image.open(f'{R}/marca/logo.png').convert('RGBA'); w=168; lg=lg.resize((w,lg.height*w//lg.width),Image.LANCZOS); L.alpha_composite(lg,(56,236)); d.text((W-60,258),c['nome'],font=F('Medium',38),fill=WH,anchor='ra'); d.text((W-60,304),c['preco'],font=F('SemiBold',50),fill=WH,anchor='ra')
    def preco(d,L):
        if c['de']:
            f=F('Medium',48); ct(d,292,c['de'],f); w=d.textlength(c['de'],font=f); d.line((W/2-w/2-8,294,W/2+w/2+8,294),fill=WH,width=4)
        o=0 if c['de'] else -70
        ct(d,390+o,c['preco'],F('SemiBold',124)); ct(d,488+o,c['extra'],F('Medium',46))
    HK,DA,TP,PR=lay(hook),lay(dados),lay(topo),lay(preco); SL=[(lay(lambda d,L,t=t: ct(d,1356,t,F('Medium',54))),a,b) for t,a,b in subs]
    E=Image.new('RGB',(W,H),(248,249,251)); d=ImageDraw.Draw(E); lg=Image.open(f'{R}/marca/logo_escuro.png').convert('RGBA'); w=520; lg=lg.resize((w,lg.height*w//lg.width),Image.LANCZOS); E.paste(lg,((W-w)//2,470),lg); N=(15,23,42);B=(37,99,235);G=(71,85,105)
    ct(d,1000,'Chama no WhatsApp',F('Medium',72),N); ct(d,1094,'(49) 3225-0065',F('SemiBold',72),B); ct(d,1212,c['fim'],F('Medium',42),N); ct(d,1276,'Aceitamos troca  ·  Financiamos',F('Regular',40),G); ct(d,1366,'Av. Belizário Ramos, 1540  ·  Lages',F('Regular',38),G); EC=cv2.cvtColor(np.array(E),cv2.COLOR_RGB2BGR)
    def scene(i,t):
        k,s,f0,z0,z1,cx,cy=SC[i]; e=ends[i]+X; u=(t-s)/(e-s); z=z0+(z1-z0)*ease(u)
        if k in 'AV':
            fr=A if k=='A' else V; f=fr[min(len(fr)-1,max(0,f0+int(round((t-s)*FPS))))]; return cv2.warpAffine(f,np.float32([[z,0,(1-z)*cx*W],[0,z,(1-z)*cy*H]]),(W,H),flags=cv2.INTER_CUBIC)
        im=PH[k]; q=z*W/1449; dy=(u-.5)*50; return cv2.warpAffine(im,np.float32([[q,0,(1-z)*cx*W],[0,q,(1-z)*cy*H+dy*(z-1)*2]]),(W,H),flags=cv2.INTER_AREA if q<.9 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    ip=[n for n,s in enumerate(c['sc']) if s[1]==c['pc']][0]; p0,p1=SC[ip][1],SC[ip+1][1]
    def frame(t):
        if t>=MAIN+X: return EC
        i=max(j for j,s in enumerate(SC) if s[1]<=t); f=scene(i,t)
        if i and t-SC[i][1]<X: q=ease((t-SC[i][1])/X); f=cv2.addWeighted(f,q,scene(i-1,t),1-q,0)
        fd=lambda a,b,r: min(ease((t-a)/r),1-ease((t-b)/r)); a=1-ease((t-SC[1][1])/.3); f[:740]=(f[:740]*(1-(1-GR[:740])*np.float32(a))).astype(np.uint8) if a>0 else f[:740]; over(f,HK,a); over(f,DA,a)
        over(f,TP,ease((t-SC[1][1]-.1)/.35)*(1-ease((t-p0)/.3)+ease((t-p1)/.3))); over(f,PR,fd(p0+.2,p1-.1,.3))
        for l,s,e in SL:
            if s<=t<=e+.16: over(f,l,fd(s,e,.16))
        if t>MAIN: q=ease((t-MAIN)/X); f=cv2.addWeighted(EC,q,f,1-q,0)
        return f
    TOT=MAIN+END
    if mode=='s':
        ts=[0]+[x for s,e in zip(SC[1:],ends[1:]) for x in (s[1]+.5,(s[1]+e)/2,e-.05)]+[TOT-.2]; im=[cv2.resize(frame(t),(324,576),interpolation=cv2.INTER_AREA) for t in ts]; im+=[im[-1]*0]*((-len(im))%6); cv2.imwrite(f'rp_{car}.jpg',np.vstack([np.hstack(im[i:i+6]) for i in range(0,len(im),6)]))
        r=[]
        for i in np.linspace(C[car]['plate0']-18,min(len(V)-1,C[car]['plate0']+22),14): r.append(cv2.resize(V[int(i)][850:1250,480:1080],(300,200)))
        cv2.imwrite(f'rq_{car}.jpg',np.vstack([np.hstack(r[:7]),np.hstack(r[7:])])); return
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'rm_{car}.mp4'],stdin=subprocess.PIPE)
    for n in range(int(TOT*FPS)): p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0; ms=int(MAIN*1000)
    fc=f'[1:a]loudnorm=I=-14:TP=-1.5,adelay=400|400[n];[2:a]volume=0.20,atrim=0:{MAIN+.35},afade=t=in:d=0.2,afade=t=out:st={MAIN-.35}:d=0.7[m];[3:a]loudnorm=I=-17:TP=-1.5,atrim=0:3.4,afade=t=in:d=0.3,afade=t=out:st=2.7:d=0.7,adelay={ms}|{ms}[j];[n][m][j]amix=inputs=3:duration=longest:normalize=0,alimiter=limit=0.89,aresample=48000[a]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'rm_{car}.mp4','-i',f'{car}.mp3','-stream_loop','-1','-i',f'{R}/trilhas/{c["trilha"]}','-i',f'{R}/trilhas/jingle/{c["vin"]}','-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'RV_{car}_video.mp4'],check=True); cv2.imwrite(f'RV_{car}_capa.jpg',frame(0),[1,95]); print('ok',TOT)
main(sys.argv[1],sys.argv[2])
