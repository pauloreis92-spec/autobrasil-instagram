import sys, subprocess, numpy as np
D0 = '/tmp/claude-0/-home-claude/1256a3c6-c322-56ec-9495-4440e659888a/scratchpad/fecha/'
src = open(D0 + 'fecha.py').read().split("import os; os.makedirs(D + 'out'")[0]
sys.argv = ['x', 'ka', 'full']; exec(src)
B = D0 + 'b/'
ys = np.arange(H); g = np.zeros((H, W, 4), np.uint8); g[..., :3] = (10, 16, 32)
a = np.clip((640 - ys) / 640, 0, 1) ** 1.2 * 215 + np.clip((ys - 1280) / 400, 0, 1) ** 1.1 * 225
g[..., 3] = np.clip(a, 0, 255)[:, None].astype(np.uint8); GR = Image.fromarray(g)
def lay(t):
    fr = GR.copy(); fr.alpha_composite(BADGE, (0, 262)); fr.alpha_composite(LOGO, (W - 190, 1210))
    for cena, fi, a, b in SC:
        if a <= t < b or (b == TOTAL and t >= a):
            a0 = min(a2 for c2, f2, a2, b2 in SC if c2 == cena); al = 1.0 if a0 == 0 else min(1.0, (t - a0) / 0.22)
            for L, y in ((TOP[cena], 338), (BOT[cena], 1392)):
                if al < 1: arr = np.asarray(L).copy(); arr[..., 3] = (arr[..., 3] * al).astype(np.uint8); L = Image.fromarray(arr)
                fr.alpha_composite(L, ((W - L.width) // 2, int(y + 26 * (1 - al))))
            break
    return fr
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-i', B + 'base_ka.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-filter_complex', f'[0:v][1:v]overlay=0:0:format=auto,trim=0:{TOTAL}[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', B + 'mudo_ka.mp4'], stdin=subprocess.PIPE)
for n in range(int(TOTAL * 30)): ff.stdin.write(lay(n / 30).tobytes())
ff.stdin.close(); ff.wait()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', B + 'mudo_ka.mp4', '-i', D0 + 'out/mix_ka.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', B + 'FechaAno_ka_real.mp4'], check=True)
print('ok', TOTAL)
