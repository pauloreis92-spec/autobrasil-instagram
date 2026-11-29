import json,subprocess
E='/home/claude/serie/ep01/'
c=json.load(open(E+'build/cues.json'));tot=c['tot']
ins=['-i',E+'v/trilha.mp3'];fv=[];vo=[];sf=[]
for k,cu in enumerate(c['cues']):
    ins+=['-i',E+cu['f']];ms=int(cu['t']*1000);lab=f'c{k}'
    fv.append(f"[{k+1}:a]aformat=sample_rates=44100:channel_layouts=stereo,volume={cu['vol']},adelay={ms}|{ms},apad=whole_dur={tot}[{lab}]")
    (sf if cu['f'].startswith('v/sfx') else vo).append(f'[{lab}]')
fv.append(''.join(vo)+f"amix=inputs={len(vo)}:normalize=0,asplit=2[vox][vkey]")
fv.append(''.join(sf)+f"amix=inputs={len(sf)}:normalize=0[sfx]")
fv.append(f"[0:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.42,atrim=0:{tot},afade=t=in:d=0.8,afade=t=out:st={tot-2.2}:d=2.2[mus]")
fv.append("[mus][vkey]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=450[musd]")
fv.append(f"[vox][sfx][musd]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,atrim=0:{tot}[out]")
cmd=['ffmpeg','-loglevel','error','-y']+ins+['-filter_complex',';'.join(fv),'-map','[out]','-ar','48000','-c:a','aac','-b:a','192k',E+'build/audio.m4a']
subprocess.run(cmd,check=True);print('audio ok')
