import json,subprocess
WK='/home/claude/ep4work'
tl=json.load(open(f'{WK}/timeline2.json')); total=tl['total']; fb0,fb1=tl['fb']
run=lambda c: subprocess.run(c,check=True)
ins=[];fc=[];lab=[]
def add(path,delay,vol,pre='',opts=()):
    i=len(ins)//2 if not hasattr(add,'n') else add.n
    add.n=i+1; ins.extend(list(opts)+['-i',path]); fc.append(f'[{i}:a]{pre}aresample=44100,aformat=channel_layouts=stereo,volume={vol},adelay={int(delay*1000)}:all=1[v{i}]'); lab.append(f'[v{i}]')
add.n=0
for k,t,d in tl['cues']:
    add(tl['aud'][k],t,1.0,'loudnorm=I=-17:TP=-2:LRA=7,')
SF={'ronco':(f'{WK}/v2/ronco.mp3',1.0,'afade=t=out:st=2.2:d=0.5,'),'senha':(f'{WK}/sfx/senha.wav',1.6,''),'resposta':(f'{WK}/sfx/resposta.wav',1.2,''),'vento':(f'{WK}/v2/vento.mp3',0.55,'atrim=2:5.8,asetpts=PTS-STARTPTS,afade=t=in:d=0.3,afade=t=out:st=3.0:d=0.8,')}
for n,t in tl['sfx']:
    p,v,pre=SF[n]; v=v*0.6 if (n in ('senha','resposta') and fb0<t<fb1) else v
    add(p,t,v,pre)
end=total-0.9
add(f'{WK}/sfx/chuva1.mp3',0,0.14,f'atrim=0:{total},afade=t=in:d=0.4,afade=t=out:st={total-0.5}:d=0.5,',('-stream_loop','-1'))
add(f'{WK}/sfx/musica.mp3',0,0.30,f'atempo=0.96,atrim=0:{fb0+0.3},afade=t=in:d=1.5,afade=t=out:st={fb0-0.9}:d=1.2,')
rest=end-fb1+0.4
add(f'{WK}/sfx/musica.mp3',fb1-0.4,0.30,f'atempo=0.96,atrim={fb0}:{fb0+rest},asetpts=PTS-STARTPTS,afade=t=in:d=1.2,afade=t=out:st={rest-0.06}:d=0.06,')
dur=fb1-fb0+0.9
add(f'{WK}/v2/musica_fb.mp3',fb0-0.4,0.40,f'atempo={min(1.0,45.0/dur):.4f},atrim=0:{dur},afade=t=in:d=1.0,afade=t=out:st={dur-1.5}:d=1.5,')
fc.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0:duration=longest,alimiter=limit=0.9,atrim=0:{total}[o]')
run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[o]','-ar','44100',f'{WK}/mix2_raw.wav'])
run(['ffmpeg','-v','error','-y','-i',f'{WK}/mix2_raw.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','44100',f'{WK}/mix2.wav'])
out='/home/claude/saida/A Aguia Ep4 v2 - O Que Brilha.mp4'
run(['ffmpeg','-v','error','-y','-i',f'{WK}/video2.mp4','-i',f'{WK}/mix2.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','23','-preset','medium','-maxrate','3400k','-bufsize','6800k','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out])
run(['ffmpeg','-v','error','-y','-i',f'{WK}/mix2.wav','-ac','1','-ar','22050','-b:a','64k','/home/claude/autobrasil-instagram/serie/ep04_novo/p/conf_ep_v2.mp3'])
print('ok',total)
