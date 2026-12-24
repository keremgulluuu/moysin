# hareket olcumu: donan kare, tek karelik sicrama, tek karelik parlama. python olc_hareket.py video
import sys, subprocess, numpy as np
p = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-vf', 'scale=320:180:flags=area,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
V = np.frombuffer(p, np.uint8).reshape(-1, 180, 320).astype(np.float32); D = np.abs(np.diff(V, axis=0)).mean((1, 2)); n = len(V); VU = 60 / 128
print('kare', n, 'ortalama fark', round(D.mean(), 2), 'ortanca', round(float(np.median(D)), 2), 'en az', round(float(D.min()), 3))
print('donan kare (<.05):', [(i + 1, round((i + 1) / 60, 2)) for i in np.where(D < .05)[0]][:20])
az = np.where(D < .25)[0]; print('cok az hareket (<.25):', len(az), [round((i + 1) / 60, 2) for i in az][:30])
S = [(round((i + 1) / 60, 3), round((i + 1) / 60 / VU, 2), round(float(D[i]), 1), round(float(max(D[i - 1], D[i + 1])), 1)) for i in range(1, n - 2) if D[i] > 6 and D[i] > 2.6 * max(D[i - 1], D[i + 1])]
print('tek karelik sicrama (sn, vurus, fark, komsu):'); [print('  ', s) for s in S]
P = [(round((i + 1) / 60, 3), round(float(D[i]), 1), round(float(D[i + 1]), 1), round(float(np.abs(V[i + 2] - V[i]).mean()), 1)) for i in range(1, n - 3) if D[i] > 5 and D[i + 1] > 5 and np.abs(V[i + 2] - V[i]).mean() < .35 * min(D[i], D[i + 1])]
print('tek karelik parlama (gidip geri donen):', P)
M = V.mean((1, 2)); print('parlaklik: ilk kare', round(M[0], 1), 'en az', round(M.min(), 1), 'en cok', round(M.max(), 1))
