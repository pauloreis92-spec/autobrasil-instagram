import sys, subprocess, numpy as np
car = sys.argv[1]
D0 = '/tmp/claude-0/-home-claude/1256a3c6-c322-56ec-9495-4440e659888a/scratchpad/fecha/'
M = '/tmp/claude-0/-home-claude/1256a3c6-c322-56ec-9495-4440e659888a/scratchpad/busca/meta/'
src = open(D0 + 'fecha.py').read().split("import os; os.makedirs(D + 'out'")[0]
sys.argv = ['x', car, 'full']; exec(src)
B = D0 + 'b/'
# trechos da filmagem real (inicio, fim, fator de tempo)
SEG = {'polo': [(0, 14.6, 1.0), (16.2, 20.2, 1.0), (27.2, 31.4, 1.0)], 'celta': [(0, 16.8, 1.05), (21.6, 26.0, 1.0)]}[car]
ys = np.arange(H)
# mascara do desfoque: cobre as legendas antigas (topo ate 400, base desde 1340)
m = np.clip((440 - ys) / 50, 0, 1) + np.clip((ys - 1300) / 50, 0, 1)
Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)[:, None].repeat(W, 1)).save(B + 'mask.png')
parts = ''; lab = ''
for i, (a, b, f) in enumerate(SEG):
    parts += f'[0:v]trim={a}:{b},setpts={f}*(PTS-STARTPTS),fps=30[s{i}];'; lab += f'[s{i}]'
fc = parts + f'{lab}concat=n={len(SEG)}:v=1:a=0,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.6,split[a][b];[b]gblur=sigma=45[bl];[1:v]format=gray,scale={W}:{H}[mk];[a][bl][mk]maskedmerge[v]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', M + f'{car}_meta.mp4', '-loop', '1', '-i', B + 'mask.png', '-filter_complex', fc, '-map', '[v]', '-t', str(TOTAL + 0.2), '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', B + f'base_{car}.mp4'], check=True)
g = np.zeros((H, W, 4), np.uint8); g[..., :3] = (10, 16, 32)
a = np.clip((560 - ys) / 300, 0, 1) ** 1.1 * 238 + np.clip((ys - 1240) / 160, 0, 1) ** 1.1 * 238
g[..., 3] = np.clip(a, 0, 255)[:, None].astype(np.uint8); GR = Image.fromarray(g)
def lay(t):
    fr = GR.copy(); fr.alpha_composite(BADGE, (0, 96)); fr.alpha_composite(LOGO, ((W - LOGO.width) // 2, 1640))
    for cena, fi, a, b in SC:
        if a <= t < b or (b == TOTAL and t >= a):
            a0 = min(a2 for c2, f2, a2, b2 in SC if c2 == cena); al = 1.0 if a0 == 0 else min(1.0, (t - a0) / 0.22)
            for L, y in ((TOP[cena], 180), (BOT[cena], 1400)):
                if al < 1: arr = np.asarray(L).copy(); arr[..., 3] = (arr[..., 3] * al).astype(np.uint8); L = Image.fromarray(arr)
                fr.alpha_composite(L, ((W - L.width) // 2, int(y + 26 * (1 - al))))
            break
    return fr
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-i', B + f'base_{car}.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-filter_complex', f'[0:v][1:v]overlay=0:0:format=auto,trim=0:{TOTAL}[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', B + f'mudo_{car}.mp4'], stdin=subprocess.PIPE)
for n in range(int(TOTAL * 30)): ff.stdin.write(lay(n / 30).tobytes())
ff.stdin.close(); ff.wait()
out = B + f'FechaAno_{car}_real.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', B + f'mudo_{car}.mp4', '-i', D0 + f'out/mix_{car}.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', 'fps=1/2.5,scale=216:-2,tile=10x1', '-frames:v', '1', B + f'chk_{car}_real.jpg'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-frames:v', '1', '-q:v', '2', B + f'thumb_{car}_real.jpg'], check=True)
print('ok', car, TOTAL)
