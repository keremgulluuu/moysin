# Filmi kaydeder (sessiz): python render.py taslak | son   -> ../cikti/taslak.mp4 | ../cikti/film_sessiz.mp4
import sys, subprocess, threading, queue
from film import *
son = sys.argv[1] == 'son'; w, h, a, b = (2560, 1440, 20, 80) if son else (1280, 720, 5, 14); N = 1800; cik = '../cikti/' + ('film_sessiz.mp4' if son else 'taslak.mp4')
F = kur(); O = Oynat(F, w, h, a, b); O.kare(0)
renk_ = ['-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']; kod = ['-preset', 'p7', '-tune', 'hq', '-rc', 'vbr', '-cq', '18' if son else '24', '-b:v', '0', '-maxrate', '140M', '-bufsize', '280M', '-spatial-aq', '1', '-temporal-aq', '1', '-bf', '3', '-g', '60']
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'nv12', '-s', f'{w}x{h}', '-r', '60', *renk_, '-i', '-', '-c:v', 'h264_nvenc', *kod, '-profile:v', 'high', *renk_, '-pix_fmt', 'yuv420p', '-movflags', '+faststart', cik], stdin=subprocess.PIPE); q = queue.Queue(6)
def yaz():
    while (d := q.get()) is not None: p.stdin.write(d)
th = threading.Thread(target=yaz); th.start(); t0 = time.time()
for n in range(N):
    O.kare(n); q.put(O.nv12())
    if n % 150 == 149: print(f'{n + 1}/{N} kare, {(n + 1) / (time.time() - t0):.1f} kare/sn', flush=True)
q.put(None); th.join(); p.stdin.close(); print('bitti', p.wait(), cik, round(time.time() - t0), 'sn')
