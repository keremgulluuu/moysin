# Filmi kurar. kullanim: film.py kare t..  |  film.py serit t0 t1 n [ad]
import sys, time
from sahne1 import *
from sahne2 import *
from sahne3 import *
from sahne6 import *
def kur(yalniz=None):
    F = Film(); dok_uret(F); F.tus = []
    for f in (ofis, uygulama, istem, kurgu, hareket, silici, altyazi, kapak, sizinti, final): f(F)
    F.isi = lambda t: .16 if t < B(24) else .05
    return F
def serit(O, T, sut=4, boy=640, ad='serit', yaz=True):
    G = []; h = boy * 9 // 16
    for t in T: O.kare(round(t * FPS - .5), t); im = Image.fromarray(O.rgb(1)).resize((boy, h), Image.BOX if O.g.w % boy == 0 else 3); ImageDraw.Draw(im).text((6, 4), f'{t:.2f}s b{t/VU:.2f} N{O.N} k{O.nk}', fill=(255, 255, 0)); G.append(im)
    S = Image.new('RGB', (boy * sut, h * math.ceil(len(G) / sut)))
    for i, im in enumerate(G): S.paste(im, ((i % sut) * boy, (i // sut) * h))
    S.save(f'../cikti/{ad}.jpg', quality=88); return S.size
if __name__ == '__main__':
    t0 = time.time(); F = kur(); m = sys.argv[1]; O = Oynat(F, 1280, 720, 8, 40); print('katman', len(F.L), 'anahtar', len(F.M) * 2, 'kurulum', round(time.time() - t0, 1)); t0 = time.time()
    if m == 'kareler':
        for i, t in enumerate(KARE_T): O.kare(round(t * FPS - .5), t); Image.fromarray(O.rgb()).resize((640, 360), Image.LANCZOS).save(DK + f'ff_{i:02d}.png', compress_level=1)
    elif m == 'sayfa': print(serit(O, [float(q) for q in sys.argv[3:]], 3, 640, sys.argv[2]))
    elif m == 'kare': print(serit(O, [float(q) for q in sys.argv[2:]], min(3, len(sys.argv) - 2), 1280 if len(sys.argv) < 5 else 640, 'kare'))
    else: a, b, n = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); print(serit(O, np.linspace(a, b, n), 5 if n > 12 else 4, 384 if n > 12 else 480, 'serit'))
    print('cizim', round(time.time() - t0, 1))
