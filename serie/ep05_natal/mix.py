#!/usr/bin/env python3
import json, subprocess
WK = '/home/claude/ep5work'
tl = json.load(open(f'{WK}/timeline.json'))
T = tl['total']
SF = {'chaves': ('chaves.mp3', 0.55, 'atrim=0:1.4,afade=t=out:st=1.0:d=0.4,'), 'piano2': ('piano2.mp3', 0.6, ''),
      'sino': ('sino.mp3', 0.5, ''), 'click': ('click.mp3', 0.9, ''), 'bipes': ('bipes.mp3', 0.6, ''),
      'porta': ('porta.mp3', 0.6, 'atrim=0:2.5,afade=t=out:st=2.0:d=0.5,'), 'papel': ('papel.mp3', 0.45, 'atrim=0:1.5,afade=t=out:st=1.1:d=0.4,'),
      'ronco': ('ronco.mp3', 2.0, ''), 'toc': ('toc.wav', 2.0, ''), 'toc2': ('toc.wav', 1.5, 'asetrate=44100*1.25,aresample=44100,')}
inp, fl, labs = [], [], []


def add(path, t, vol, pre='', loop=False):
    i = len(inp) // (4 if loop else 2) if False else None
    if loop: inp.extend(['-stream_loop', '-1', '-i', path])
    else: inp.extend(['-i', path])
    k = sum(1 for x in inp if x == '-i') - 1
    lab = f'a{k}'
    fl.append(f'[{k}:a]aresample=44100,aformat=channel_layouts=stereo,{pre}volume={vol},adelay={int(t*1000)}|{int(t*1000)}[{lab}]')
    labs.append(lab)


for f, t in tl['voice']:
    add(f, t, 1.0, 'loudnorm=I=-16:TP=-1.5,')
# chuva no bloco 1 (ate o fim do plano da porta)
porta_end = next(s[1] + s[2] for s in tl['shots'] if s[0] == 'k_porta.mp4')
add(f'{WK}/au/chuva1.mp3', 0, 0.16, f'atrim=0:{porta_end},afade=t=in:d=0.3,afade=t=out:st={porta_end-0.8}:d=0.8,', loop=True)
# trilha suave do bloco 2 ate a cancao
b2 = porta_end; song = tl['song']
add(f'{WK}/au/trilha.mp3', b2, 0.09, f'atrim=0:{song-b2},afade=t=in:d=1.0,afade=t=out:st={song-b2-1.0}:d=1.0,', loop=True)
add(f'{WK}/au/natal2.mp3', song, 0.8, 'afade=t=out:st=14.3:d=0.7,')
for nm, t in tl['sfx']:
    if nm == 'chuva': continue
    f, v, pre = SF[nm]
    add(f'{WK}/au/{f}', t, v, pre)
add(f'{WK}/au/click.mp3', T - 0.14, 1.0)
fl.append(''.join(f'[{l}]' for l in labs) + f'amix=inputs={len(labs)}:normalize=0,atrim=0:{T},alimiter=limit=0.95[m]')
open(f'{WK}/mix_filter.txt', 'w').write(';\n'.join(fl))
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex_script', f'{WK}/mix_filter.txt', '-map', '[m]', '-ar', '44100', f'{WK}/mix.wav'], check=True)
out = '/home/claude/saida/A Aguia Ep5 v1 - Puxa a Cadeira.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{WK}/video.mp4', '-i', f'{WK}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{WK}/mix.wav', '-ac', '1', '-b:a', '64k', f'{WK}/conf.mp3'], check=True)
print('ok', out)
