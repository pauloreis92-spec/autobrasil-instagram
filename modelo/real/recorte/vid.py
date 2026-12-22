import sys, subprocess, glob, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
from scipy.spatial import ConvexHull
sys.argv, ARG = ['x'], sys.argv
import gen as G
F=G.F; W,H,FPS=1080,1920,30; NAVY=G.NAVY; BLUE=G.BLUE; GR=(60,72,92); WH=(255,255,255)
# cenas: (tipo, inicio falado, extra)
C={'polo':dict(top=(226,234,246),mid=(240,244,250),fl=(222,227,235),pill='2020 · IPVA 2026 pago',word='POLO',wc=BLUE,ws=392,price='R$ 69.900',de='R$ 73.900',
    sc=[('A',0,None),('6',6.9,'Ar-condicionado'),('B',8.75,'Rodas de liga leve'),('A',10.1,'gift')]),
 'classic':dict(top=(250,244,232),mid=(247,240,226),fl=(226,218,204),pill='2014 · Sedã 1.0',word='CLASSIC',wc=BLUE,ws=222,price='R$ 31.900',de='R$ 33.900',
    sc=[('A',0,None),('B',3.1,'Porta-malas grande'),('6',4.25,'Direção hidráulica'),('A',5.5,None),('B',8.5,'gift')]),
 'celta':dict(top=(120,168,232),mid=(170,202,242),fl=(176,188,206),pill='Celta 2015',word='COMPLETO',wc=WH,ws=182,price='R$ 34.900',de=None,
    sc=[('A',0,None),('6',2.2,'Ar e direção hidráulica'),('5',4.2,'Vidros e travas elétricas'),('B',6.05,None),('A',7.8,'gift')])}
def bg(c):
    a=np.zeros((H,W,3)); y=np.arange(H); h=1050
    for k in range(3): a[:,:,k]=np.where(y<h,np.interp(y,[0,h],[c['top'][k],c['mid'][k]]),np.interp(y,[h,h+300,H],[c['fl'][k]-10,c['fl'][k],c['fl'][k]]))[:,None]
    b=cv2.GaussianBlur(a.astype('uint8'),(0,0),45).astype(float)+np.random.default_rng(1).normal(0,1.4,(H,W))[:,:,None]
    return Image.fromarray(b.clip(0,255).astype('uint8'))
def cutB(car):
    im=Image.open(f'n/{car}_f0.png'); a=np.array(im.split()[3])>128; l,n=nd.label(a); s=nd.sum(a,l,range(1,n+1)); k=nd.binary_erosion(nd.binary_fill_holes(l==1+np.argmax(s)),iterations=2)
    al=Image.fromarray((k*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.6)); im.putalpha(al); return im.crop(al.getbbox())
def carlayer(car,side):
    c=Image.open(f'n/{car}.png') if side=='A' else cutB(car)
    w=1010; c=c.resize((w,c.height*w//c.width),Image.LANCZOS)
    if c.height>690: w=w*690//c.height; c=c.resize((w,690),Image.LANCZOS)
    x=(W-w)//2; y=1265-c.height; L=Image.new('RGBA',(W,H),(0,0,0,0)); al=np.array(c.split()[3])
    p=np.array([(i,np.nonzero(al[:,i]>128)[0].max()) for i in range(6,w-6,6) if (al[:,i]>128).any()]); h=p[ConvexHull(p).vertices]
    for off,bl,op in ((10,34,.38),(2,9,.55)):
        s=Image.new('L',(W,H),0); ImageDraw.Draw(s).polygon([(int(a+x),int(b+y+off)) for a,b in h],fill=int(255*op)); s=s.filter(ImageFilter.GaussianBlur(bl)); S=Image.new('RGBA',(W,H),(20,24,34,0)); S.putalpha(s); L=Image.alpha_composite(L,S)
    L.alpha_composite(c,(x,y)); a=np.array(L).astype(np.float32); a[...,:3]*=a[...,3:]/255; return cv2.cvtColor(a,cv2.COLOR_RGBA2BGRA)
def over(f,l):
    a=l[...,3:]; return cv2.add(cv2.convertScaleAbs(f*(1-a/255)),cv2.convertScaleAbs(l[...,:3]))
def lay(fn):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); fn(ImageDraw.Draw(L),L); a=np.array(L).astype(np.float32); a[...,:3]*=a[...,3:]/255; return cv2.cvtColor(a,cv2.COLOR_RGBA2BGRA)
def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
def main(car,stills):
    c=C[car]; T0=.35; nd_=G.dur(f'narr_{car}.mp3'); mainT=T0+nd_+.5; vin=f'{G.REPO}/trilhas/jingle/{G.CARS[car]["vinheta"]}'; endd=min(G.dur(vin),4.6); total=mainT+endd
    BGi=bg(c); B0=cv2.cvtColor(np.array(BGi),cv2.COLOR_RGB2BGR)
    def word(d,L): f=F('Black',c['ws']); d.text((W/2,440 if c['ws']>300 else 465 if c['ws']>200 else 480),c['word'],font=f,fill=c['wc'],anchor='mm')
    WORD=lay(word); CAR={s:carlayer(car,s) for s in 'AB'}
    fs=sorted(glob.glob(f'f_{car}/*.jpg')); IN={}
    for k in '56':
        im=cv2.imread(fs[int(k)]); s=1330/im.shape[0]; IN[k]=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4)
    def base(d,L):
        d.rectangle((0,1290,W,H),fill=WH); f=F('ExtraBold',128)
        if c['de']:
            f2=F('Medium',46); d.text((64,1312),c['de'],font=f2,fill=GR); w=d.textlength(c['de'],font=f2); d.line((58,1342,70+w,1342),fill=(220,60,50),width=5); d.text((64,1362),c['price'],font=f,fill=NAVY)
        else: d.text((64,1335),c['price'],font=f,fill=NAVY)
        x=64+d.textlength(c['price'],font=f)+36
        d.text((x,1372),'até 31/12',font=F('Bold',42),fill=BLUE); d.text((x,1424),'troca e',font=F('Medium',34),fill=GR) if False else d.text((x,1426),'com presente',font=F('Medium',34),fill=GR)
    BASE=lay(base)
    def topo(d,L):
        d.rounded_rectangle((40,104,250,250),28,fill=WH); lg=G.logo(170); L.alpha_composite(lg.convert('RGBA'),(60,120)); f=F('Bold',42); w=d.textlength(c['pill'],font=f); d.rounded_rectangle((W-60-w-64,140,W-60,216),38,fill=WH); d.text((W-92-w,178),c['pill'],font=f,fill=NAVY,anchor='lm')
    TOPO=lay(topo)
    def label(t):
        def fn(d,L):
            if t=='gift':
                d.rounded_rectangle((60,262,W-60,560),36,fill=BLUE); d.text((W/2,318),'Escolha seu presente',font=F('Medium',44),fill=WH,anchor='mm'); d.text((W/2,400),'Transferência paga',font=F('ExtraBold',74),fill=WH,anchor='mm'); d.text((W/2,494),'ou tanque cheio',font=F('ExtraBold',74),fill=WH,anchor='mm')
            else:
                f=F('ExtraBold',62); w=d.textlength(t,font=f); d.rounded_rectangle(((W-w)/2-44,262,(W+w)/2+44,372),55,fill=BLUE); d.text((W/2,317),t,font=f,fill=WH,anchor='mm')
        return lay(fn)
    LB={t:label(t) for _,_,t in c['sc'] if t}
    subs=[(t,a+T0,b+T0) for t,a,b in G.chunks(car)]; SL={}
    def sub(t):
        if t not in SL: SL[t]=lay(lambda d,L: d.text((W/2,1572),t,font=F('Medium',46 if len(t)<34 else 42),fill=NAVY,anchor='mm'))
        return SL[t]
    SC=[(k,(0 if s==0 else s+T0-.15),t) for k,s,t in c['sc']]; ends=[s for _,s,_ in SC[1:]]+[mainT]
    def scene(i,t):
        k,s,lb=SC[i]; u=(t-s)/(ends[i]-s+.5); 
        if k in 'AB':
            f=B0
            if not lb:
                f=over(f,cv2.warpAffine(WORD,np.float32([[1,0,(-14 if k=='A' else 14)*u],[0,1,0]]),(W,H)))
            else: f=f.copy()
            z=1+.045*ease(u); dx=(16 if k=='A' else -16)*(u-0) 
            if i>0: dx+=(1-ease((t-s)/.7))*(130 if k=='A' else -130)
            M=np.float32([[z,0,(1-z)*540+dx*(1 if i else .6)],[0,z,(1-z)*1265]]); f=over(f,cv2.warpAffine(CAR[k],M,(W,H),flags=cv2.INTER_LINEAR))
        else:
            im=IN[k]; r=im.shape[1]-W-4; x=r*(.35+.3*ease(u)); f=B0.copy(); f[:1330]=cv2.warpAffine(im,np.float32([[1,0,-x],[0,1,0]]),(W,1330))
        if lb: 
            q=ease((t-s-.1)/.35); 
            if q>0: f=over(f,LB[lb]*np.float32(q))
        return f
    EC=G.end_card(car)
    def frame(t):
        if t>=mainT+.4: return EC
        i=max(j for j,(k,s,_) in enumerate(SC) if s<=t); f=scene(i,min(t,mainT))
        if i and t-SC[i][1]<.45: q=ease((t-SC[i][1])/.45); f=cv2.addWeighted(f,q,scene(i-1,t),1-q,0)
        f=over(over(f,BASE),TOPO)
        for tx,a,b in subs:
            if a<=t<b: f=over(f,sub(tx))
        if t>mainT: q=ease((t-mainT)/.4); f=cv2.addWeighted(EC,q,f,1-q,0)
        return f
    if stills:
        ts=[0]+[min(s+1.1,e-.1) for (_,s,_),e in zip(SC[1:],ends[1:])]+[total-1]; ims=[cv2.resize(frame(t),(405,720),interpolation=cv2.INTER_AREA) for t in ts]; cv2.imwrite(f'/tmp/sv_{car}.jpg',np.hstack(ims)); print(car,round(total,1)); return
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',f'out/m2_{car}.mp4'],stdin=subprocess.PIPE)
    end=None
    for n in range(int(total*FPS)): p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close(); p.wait()
    cc=G.CARS[car]; tr=f'{G.REPO}/trilhas/{cc["trilha"]}'
    fc=(f'[1:a]loudnorm=I=-14:TP=-1.5,adelay=350|350[n];[2:a]volume=0.18,atrim=0:{mainT+.3},afade=t=in:d=0.2,afade=t=out:st={mainT-.4}:d=0.7[m];[3:a]loudnorm=I=-17:TP=-1.5,atrim=0:{endd},afade=t=in:d=0.3,afade=t=out:st={endd-.7}:d=0.7,adelay={int(mainT*1000)}|{int(mainT*1000)}[j];[n][m][j]amix=inputs=3:normalize=0,atrim=0:{total},alimiter=limit=0.95[a]')
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'out/m2_{car}.mp4','-i',f'narr_{car}.mp3','-stream_loop','-1','-i',tr,'-i',vin,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'out/AB_{car}_nova_2112.mp4'],check=True)
    cv2.imwrite(f'out/AB_{car}_nova_2112_capa.jpg',frame(0),[1,94]); print('ok',car,total)
main(ARG[1],'--stills' in ARG)
