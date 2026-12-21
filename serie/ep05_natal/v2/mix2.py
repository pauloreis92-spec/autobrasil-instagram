#!/usr/bin/env python3
import json, subprocess, sys
WK = '/home/claude/ep5work'; V2 = f'{WK}/v2'
tl = json.load(open(f'{V2}/timeline2.json'))
T = tl['total']
SF = {'chaves': ('au/chaves.mp3', 0.55, 'atrim=0:1.4,afade=t=out:st=1.0:d=0.4,'), 'piano2': ('au/piano2.mp3', 0.6, ''),
      'sino': ('au/sino.mp3', 0.5, ''), 'click': ('au/click.mp3', 0.9, ''), 'bipes': ('au/bipes.mp3', 0.6, ''),
      'porta': ('au/porta.mp3', 0.6, 'atrim=0:2.5,afade=t=out:st=2.0:d=0.5,'), 'papel': ('au/papel.mp3', 0.45, 'atrim=0:1.5,afade=t=out:st=1.1:d=0.4,'),
      'ronco': ('au/ronco.mp3', 2.0, ''), 'toc': ('au/toc.wav', 2.0, ''), 'toc2': ('au/toc.wav', 1.5, 'asetrate=44100*1.25,aresample=44100,'),
      'vibra': ('v2/au2/vibra.wav', 0.8, '')}
inp, fl, labs = [], [], []


def add(path, t, vol, pre='', loop=False):
    if loop: inp.extend(['-stream_loop', '-1'])
    inp.extend(['-i', path])
    k = sum(1 for x in inp if x == '-i') - 1
    fl.append(f'[{k}:a]aresample=44100,aformat=channel_layouts=stereo,{pre}volume={vol},adelay={int(t*1000)}|{int(t*1000)}[a{k}]')
    labs.append(f'a{k}')


for f, t in tl['voice']:
    add(f, t, 1.0, 'loudnorm=I=-16:TP=-1.5,')
porta_end = next(s[1] + s[2] for s in tl['shots'] if s[0] == 'k_porta.mp4')
add(f'{WK}/au/chuva1.mp3', 0, 0.16, f'atrim=0:{porta_end},afade=t=in:d=0.3,afade=t=out:st={porta_end-0.8}:d=0.8,', loop=True)
m0, m1, song, inst, hook = tl['music'], tl['music_end'], tl['song'], tl['inst'], tl['hook']
# trilha suave: do showroom ate a sala; e do Tiao ate a cancao
add(f'{WK}/au/trilha.mp3', porta_end, 0.09, f'atrim=0:{m0-porta_end+0.5},afade=t=in:d=1.0,afade=t=out:st={m0-porta_end-0.5}:d=1.0,', loop=True)
add(f'{WK}/au/trilha.mp3', m1, 0.08, f'atrim=0:{song-m1},afade=t=in:d=1.5,afade=t=out:st={song-m1-0.8}:d=0.8,', loop=True)
# trilha emocional: sala -> abraco
L = m1 - m0 + 0.8
add(f'{V2}/au2/score.mp3', m0, 0.34, f'atrim=0:{L},afade=t=in:d=1.5,afade=t=out:st={L-1.6}:d=1.6,')
# cancao
add(f'{WK}/au/natal2.mp3', song, 0.8, 'afade=t=out:st=14.3:d=0.7,')
# instrumental delicado na frase final, ate o celular vibrar
Li = hook - inst + 0.3
add(f'{V2}/au2/score.mp3', inst, 0.26, f'atrim=start=44:duration={Li},asetpts=PTS-STARTPTS,afade=t=in:d=0.8,afade=t=out:st={Li-0.6}:d=0.6,')
for nm, t in tl['sfx']:
    if nm == 'chuva': continue
    f, v, pre = SF[nm]
    add(f'{WK}/{f}', t, v, pre)
fl.append(''.join(f'[{l}]' for l in labs) + f'amix=inputs={len(labs)}:normalize=0,atrim=0:{T},alimiter=limit=0.95[m]')
open(f'{V2}/mix_filter2.txt', 'w').write(';\n'.join(fl))
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex_script', f'{V2}/mix_filter2.txt', '-map', '[m]', '-ar', '44100', f'{V2}/mix2.wav'], check=True)
out = '/home/claude/saida/A Aguia Ep5 v2 - Puxa a Cadeira.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{V2}/video2.mp4', '-i', f'{V2}/mix2.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{V2}/mix2.wav', '-ac', '1', '-b:a', '64k', f'{V2}/conf2.mp3'], check=True)
print('ok', out)
