"""Reels de utilidade (21/12/2026): ipva (placa girando de 1 a 0) e seta (setinha do tanque).
Uso: python3 util_2112.py ipva|seta SAIDA.mp4 CAPA.jpg [stills]"""
import sys, glob, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
qual,SAI,CAPA=sys.argv[1:4]; ST='stills' in sys.argv
R='/home/claude/autobrasil-instagram/'; W,H=1080,1920
F=lambda w,s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
NV=(15,23,42);BL=(37,99,235);GR=(71,85,105);WH=(255,255,255)
def e(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def ct(d,y,t,f,c,x=W/2): d.text((x,y),t,font=f,fill=c,anchor='mm')
LG=Image.open(R+'marca/logo_escuro.png').convert('RGBA'); L1=LG.resize((150,LG.height*150//LG.width),Image.LANCZOS)
def fim():
    A=Image.new('RGB',(W,H),(244,246,250)); d=ImageDraw.Draw(A); l=LG.resize((520,LG.height*520//LG.width),Image.LANCZOS); A.paste(l,((W-520)//2,480),l)
    ct(d,1030,FIM[0],F('SemiBold',60),NV); ct(d,1110,FIM[1],F('Medium',46),GR); ct(d,1200,'@auto_brasil2',F('SemiBold',50),BL); ct(d,1275,'Av. Belizário Ramos, 1540 · Lages SC',F('Regular',38),GR); return A
def sombra(im,x,y,w,h):
    s=Image.new('L',im.size,0); ImageDraw.Draw(s).ellipse((x,y,x+w,y+h),fill=110); im.paste((20,24,34),(0,0),s.filter(ImageFilter.GaussianBlur(26)))
if qual=='ipva':
    TR,VI=R+'trilhas/trilha1_pop_animado.mp3',R+'trilhas/jingle/vinheta_D_meninas_refrao.mp3'; FIM=('Salva pra não esquecer','e manda pra quem também tem carro')
    M=['Janeiro','Fevereiro','Março','Abril','Maio','Junho','Julho','Agosto','Setembro','Outubro']; U=[31,28,31,30,31,30,31,31,30,31]; T0,DT=2.6,1.15; T1=T0+10*DT; T2=T1+4.2; TOT=T2+4.6
    CAR=[]
    for c in ('polo','strada'):  # 25/12: Celta e Classic vendidos; recortes de fotos/brutas (polo20 IMG_4054, strada11 IMG_4003)
        i=Image.open(f'/home/claude/cr/n/{c}.png'); i=i.resize((800,i.height*800//i.width),Image.LANCZOS); CAR.append(i)
    def fundo():
        A=Image.new('RGB',(W,H),(236,241,249)); d=ImageDraw.Draw(A); d.rectangle((0,1290,W,H),fill=(217,224,235)); return A.filter(ImageFilter.GaussianBlur(60))
    BG=fundo()
    def placa(dig,hot):
        P=Image.new('RGBA',(900,330),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((0,0,899,329),34,fill=WH,outline=NV,width=8); d.rounded_rectangle((8,8,891,82),26,fill=(24,64,170)); d.rectangle((8,50,891,82),fill=(24,64,170)); d.text((450,45),'BRASIL',font=F('Bold',40),fill=WH,anchor='mm')
        f=F('Bold',168)
        d.text((60,205),'ABC1D2',font=f,fill=(150,160,176) if hot else NV,anchor='lm'); d.rounded_rectangle((744,98,880,314),24,fill=BL); d.text((812,206),dig,font=f,fill=WH,anchor='mm'); return P
    PL={str(k):placa(str(k),True) for k in range(10)}; PQ=placa('?',True)
    def quadro(t):
        if t>=T2:
            if t<T2+.35: return Image.blend(tab(),FM,e((t-T2)/.35))
            return FM
        if t>=T1:
            return Image.blend(meio(T1-.01),tab(),e((t-T1)/.35)) if t<T1+.35 else tab()
        return meio(t)
    def tab():
        A=BG.copy(); d=ImageDraw.Draw(A); A.paste(L1,(60,130),L1); ct(d,300,'IPVA 2027 · SC',F('ExtraBold',84),NV); ct(d,378,'pelo final da placa',F('Medium',42),GR)
        d.rounded_rectangle((60,430,W-60,1490),36,fill=WH); d.text((130,470),'Final',font=F('SemiBold',34),fill=GR); d.text((330,470),'À vista até',font=F('SemiBold',34),fill=GR); d.text((950,470),'1ª de 3x',font=F('SemiBold',34),fill=GR,anchor='ra')
        for k in range(10):
            y=570+k*92; 
            if k%2==0: d.rounded_rectangle((84,y-44,W-84,y+44),18,fill=(238,243,251))
            d.text((165,y),str((k+1)%10),font=F('ExtraBold',62),fill=BL,anchor='mm'); d.text((330,y),f'{U[k]} de {M[k].lower()}',font=F('SemiBold',46),fill=NV,anchor='lm'); d.text((950,y),f'10/{k+1:02d}',font=F('SemiBold',46),fill=NV,anchor='rm')
        ct(d,1540,'3x sem juros · carro com 20 anos ou mais: isento',F('Medium',36),GR); return A
    def meio(t):
        A=BG.copy(); d=ImageDraw.Draw(A); A.paste(L1,(60,130),L1); d.text((W-60,185),'IPVA 2027 · SC',font=F('Bold',44),fill=NV,anchor='rm')
        if t<T0: ct(d,330,'Olha o último número',F('ExtraBold',84),NV); ct(d,425,'da sua placa',F('ExtraBold',84),BL); P=PQ; k=-1; q=1
        else:
            k=int((t-T0)/DT); k=min(9,k); u=(t-T0)-k*DT; q=e(u/.22); P=PL[str((k+1)%10)]
            ct(d,318,M[k].upper(),F('Black',150 if len(M[k])<8 else 124),BL); ct(d,436,f'à vista até {U[k]}/{k+1:02d}  ou 3x a partir de 10/{k+1:02d}',F('SemiBold',44),NV)
        y=500+int((1-q)*-26); A.paste(P,(90,y),P)
        i=0 if t<T0 else (k//5)%2; c=CAR[i]; dx=int(10*(t%4)); x=125+dx; yb=1370; sombra(A,x+110,yb-105,560,80); A.paste(c,(x,yb-c.height),c); d=ImageDraw.Draw(A)
        for j in range(10):
            xx=99+j*88; on=j<=k; d.rounded_rectangle((xx,1450,xx+76,1526),20,fill=BL if j==k else (191,210,246) if on else WH); d.text((xx+38,1488),str((j+1)%10),font=F('Bold',40),fill=WH if j==k else NV,anchor='mm')
        return A
    ts=[0,1.5,3.2,6.6,13.6,16,TOT-1]
else:
    TR,VI=R+'trilhas/trilha3_premium_eletronica.mp3',R+'trilhas/jingle/vinheta_A_voa_com_a_gente.mp3'; FIM=('Seu carro tem a setinha?','Comenta o modelo e o lado')
    P=Image.open(sorted(glob.glob('/home/claude/cr/f_polo/*.jpg'))[6]).convert('RGB'); P=P.resize((P.width*2,P.height*2),Image.LANCZOS)
    T=[0,3.2,6.6,10.4,14.4]; TOT=T[-1]+4.6
    def foto(z):  # aproxima do painel de instrumentos
        w=int(1215-(1215-620)*z); h=w*16//9; cx=1000-(1000-900)*z; cy=1000-(1000-760)*z; x=max(0,min(P.width-w,int(cx-w/2))); y=max(0,min(P.height-h,int(cy-h/2))); return P.crop((x,y,x+w,y+h)).resize((W,H),Image.BICUBIC)
    BLUR=Image.blend(foto(1).filter(ImageFilter.GaussianBlur(26)),Image.new('RGB',(W,H),(10,16,32)),.62)
    gr=Image.new('L',(1,H)); gr.putdata([int(200*max(0,1-y/900)) for y in range(H)]); gr=gr.resize((W,H))
    def bomba(d,x,y,s,c):
        d.rounded_rectangle((x,y,x+130*s,y+230*s),16*s,fill=c); d.rounded_rectangle((x+22*s,y+26*s,x+108*s,y+96*s),8*s,fill=(20,30,54)); d.rounded_rectangle((x-18*s,y+222*s,x+148*s,y+246*s),8*s,fill=c)
        d.line([(x+130*s,y+130*s),(x+165*s,y+130*s),(x+165*s,y+190*s),(x+195*s,y+190*s),(x+195*s,y+70*s),(x+160*s,y+34*s)],fill=c,width=int(16*s),joint='curve')
    def seta(d,x,y,s,l,c): d.polygon([(x,y-58*s),(x,y+58*s),(x+l*92*s,y)],fill=c)
    def base(t): 
        A=BLUR.copy(); lw=Image.open(R+'marca/logo.png').convert('RGBA'); lw=lw.resize((160,lw.height*160//lw.width),Image.LANCZOS); A.paste(lw,(60,130),lw); return A
    B0=base(0); AZ=(125,180,255)
    def cena(i,t):
        u=t-T[i]
        if i==0:
            A=foto(e(t/3.4)); A.paste((8,14,30),(0,0),gr); d=ImageDraw.Draw(A); ct(d,300,'Tem uma dica escondida',F('ExtraBold',76),WH); ct(d,392,'no painel do seu carro',F('ExtraBold',76),AZ); return A
        A=B0.copy(); d=ImageDraw.Draw(A)
        if i==1:
            ct(d,380,'Repara do lado',F('ExtraBold',84),WH); ct(d,478,'da bombinha',F('ExtraBold',84),WH); bomba(d,400,720,1.7,WH)
            if u>.7: k=1+.12*abs(((u*1.6)%2)-1); seta(d,850-30*k+20,925,1.35*k,1,AZ)
            ct(d,1330,'Tem uma setinha.',F('SemiBold',64),AZ)
        elif i==2:
            l=-1 if u<1.9 else 1; ct(d,380,'Ela aponta o lado',F('ExtraBold',84),WH); ct(d,478,'do tanque',F('ExtraBold',84),AZ); bomba(d,400,720,1.7,WH); seta(d,330 if l<0 else 840,925,1.35,l,AZ)
            ct(d,1330,'Seta pra esquerda: lado do motorista' if l<0 else 'Seta pra direita: lado do passageiro',F('SemiBold',50),WH)
        else:
            ct(d,420,'1986',F('Black',250),AZ)
            for j,x in enumerate(('Um engenheiro da Ford parou','do lado errado da bomba,','num dia de chuva,','e voltou com a ideia da setinha.')):
                q=e((u-.25*j)/.4); c=tuple(int(WH[k]*q+30*(1-q)) for k in range(3)); ct(d,760+j*92,x,F('SemiBold',58),c)
            ct(d,1300,'Hoje quase todo carro tem.',F('Medium',50),AZ)
        return A
    def quadro(t):
        if t>=T[-1]: 
            u=t-T[-1]; return Image.blend(cena(3,T[-1]-.01),FM,e(u/.35)) if u<.35 else FM
        i=max(k for k in range(4) if T[k]<=t); A=cena(i,t)
        if i and t-T[i]<.35: A=Image.blend(cena(i-1,T[i]-.01),A,e((t-T[i])/.35))
        return A
    ts=[0,2.6,5,8,9.6,13,TOT-1]
FM=fim()
if ST:
    s=Image.new('RGB',(320*len(ts),569)); [s.paste(quadro(t).resize((320,569),Image.LANCZOS),(320*i,0)) for i,t in enumerate(ts)]; s.save(f'/tmp/u_{qual}.jpg',quality=90); sys.exit()
v='/tmp/mudo_%s.mp4'%qual; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',v],stdin=subprocess.PIPE)
for n in range(int(TOT*30)): p.stdin.write(quadro(n/30).tobytes())
p.stdin.close(); p.wait(); a=TOT-4.6
subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-i',TR,'-i',VI,'-filter_complex',f"[1:a]loudnorm=I=-15:TP=-1.5,atrim=0:{a+.4},afade=t=in:d=0.2,afade=t=out:st={a-.3}:d=0.7[m];[2:a]loudnorm=I=-16:TP=-1.5,atrim=0:4.6,afade=t=in:d=0.5,afade=t=out:st=3.9:d=0.7,adelay={int(a*1000)}|{int(a*1000)}[j];[m][j]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-ar','48000','-b:a','192k','-shortest','-movflags','+faststart',SAI],check=True)
quadro(1.2 if qual=='ipva' else 2.4).save(CAPA,quality=94); print('ok',TOT)
