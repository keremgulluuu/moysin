# moyşın: kendi başına çalışan küçük örnek (6 sn, 720p). python ornek.py -> ../ornekler/ornek.mp4
# Gösterdikleri: harflerin dönerek gelmesi, sallanması, dalgası, topun harflere vuruşta çarpması, renge zoom, çarpma, jöle.
import subprocess
from araclar import *
SURE_ = 6.0

def ust(F, y, h): a = F.D[h.tex](); return y.g.baz[1] + (np.where((a > 100).any(1))[0][0] / a.shape[0] - h.ay) * h.h      # harfin görünen üst kenarı

def birinci(F):
    g, c = F.sahne('bir', 0, B(8), 0); kk = K(F, par=g, el=(2.4, .09))
    tam(F, g, KREM, renk('DDD4C0'), 1.0, tit=.003); hale(F, g, -560, -420, 1900, BEYAZ, .42, akis=(26, 14, 0, 0)); toz(F, g, 34, renk('C9A98F'), 8, hiz=(-40, -14), boy=(4, 12))
    R = 62; bx, by = 0, -330; d, i = capa(F, kk, bx, by)                                     # zoom'un hedefi: topun ortası
    d.cik('s', B(8) + .012, .95, 25, 1, 'cik+').cik('y', B(8), .9, -by, 0, 'cik').cik('rz', B(8), .95, 18, 0, 'cik+')
    y = Yazi(F, i, 'moyşın', SERIF, 430, 0, 150, ara=-.012, o=20, rn=MURK, el=(1.4, .25))
    y.g.ara('s', B(3), 5., .95, 1.0, 'yum')
    top = K(F, par=i, x=y.h[0].baz[0], y=by - 500, o=30); U = [ust(F, y, h) - R + 5 for h in y.h]      # topun her harfteki temas yüksekliği
    for n, h in enumerate(y.h):
        b = 1 + n * .5; t = B(b) - .40; h.t0 = t
        h.gir('y', t, .52, 620).gir('rz', t, .52, [-16, 14][n % 2]); h.ez(B(b) + .01, .17, .55); h.har('y', B(b) - .01, B(b) + .05, 0, 26, 'at').har('y', B(b) + .05, B(b) + .5, 0, -26, 'yay')
        t2 = B(4.6) + n * .04; h.har('y', t2, t2 + .20, 0, -74, 'yum').har('y', t2 + .20, t2 + .46, 0, 74, 'yum'); h.har('rz', t2, t2 + .23, 0, 7, 'yum').har('rz', t2 + .23, t2 + .48, 0, -7, 'yum')
        halka(F, i, h.baz[0], U[n] + R, B(b), 16, 130, .4, 8, MERCAN, 28); sacil(F, i, h.baz[0], U[n] + R, B(b), 9, 190, 15, [MERCAN, MURK, BEYAZ], o=27, d=.5, seed=n, yer=90, aci=(180, 360))
    # top: yatayda sabit hız, dikeyde yer çekimi
    top.har('y', 0, B(1), 0, U[0] - (by - 500), 'yer')
    for n in range(len(y.h)):
        x0 = y.h[n].baz[0]; son = n == len(y.h) - 1; x1 = bx if son else y.h[n + 1].baz[0]; a, z = B(1 + n * .5), B(1.5 + n * .5) + (.25 if son else 0)
        top.har('x', a, z, 0, x1 - x0, 'dog')
        if son: top.har('y', a, z, 0, by - U[n], 'at')
        else: tepe = min(U[n], U[n + 1]) - 130; q0, q1 = math.sqrt(U[n] - tepe), math.sqrt(U[n + 1] - tepe); m = a + (z - a) * q0 / (q0 + q1); top.har('y', a, m, 0, tepe - U[n], 'at').har('y', m, z, 0, U[n + 1] - tepe, 'yer')
        top.ez(a, .27, .3)
    K(F, par=top, mod=2, w=2 * R, h=2 * R, r=R, renk=MERCAN, o=30); K(F, par=top, mod=1, w=2 * R, h=2 * R, r=R, p1=26, x=10, y=26, renk=SIYAH, a=.28, o=19)

def ikinci(F):
    g, c = F.sahne('iki', B(8), SURE_ + .2, 1); F.kes.append(B(8)); T = B(8); kk = K(F, par=g, el=(2.4, .09))
    tam(F, g, MERCAN, renk('C4603C'), 1.1, tit=.004); hale(F, g, -500, -400, 1900, renk('FFD9C6'), .30, akis=(26, 14, 0, 0)); toz(F, g, 30, renk('FFE9DC'), 5, hiz=(-46, -18))
    c.har('br', T, T + .4, .34, 0, 'gir'); kk.sars(T, .5, 15, .7, 12); F.efekt.append((T, .014, .4))
    for n, (r0, r1, d) in enumerate(((120, 1250, .85), (60, 900, .75), (20, 620, .62))): halka(F, g, 0, 0, T + n * .035, r0, r1, d, 24 - n * 8, KREM, 5, .8)
    sacil(F, g, 0, 0, T, 60, 1050, 24, [KREM, MURK, renk('B4522F')], o=6, d=1., seed=1, yer=200)
    a = Yazi(F, kk, 'her an', SERIF, 250, -330, -60, ara=-.012, o=20, rn=KREM, el=(1.4, .25), golge=.25); b = Yazi(F, kk, 'hareket', SANS, 190, 330, 150, ara=-.04, o=22, rn=MURK, el=(1.4, .25))
    for n, h in enumerate(a.h): t = T + .02 + n * .026; h.t0 = t; h.gir('x', t, .72, -h.baz[0] + 330).gir('rz', t, .72, -28).gir('s', t, .72, .55)
    x0, x1 = b.x0 - 40, b.x0 + b.en + 40; t = B(9.5); hp = K(F, par=b.g, mod=2, w=x1 - x0, h=230, r=44, x=(x0 + x1) / 2, y=-68, renk=renk('E9FF4F'), o=21); hp.t0 = t - .04; hp.pop(t - .03, .6).gir('rz', t - .03, .7, -9, -1.5); b.pat(t, .02, .55); b.dalga(B(10.6), .22, .035, .5)
    kk.ara('s', B(10.6), 2.6, 1, 1.06, 'yum')

if __name__ == '__main__':
    F = Film(); dok_uret(F); birinci(F); ikinci(F); F.isi = lambda t: .05; O = Oynat(F, 1280, 720, 12, 48); w, h = 1280, 720
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'nv12', '-s', f'{w}x{h}', '-r', '60', '-color_range', 'tv', '-colorspace', 'bt709', '-i', '-', '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', '../ornekler/ornek.mp4'], stdin=subprocess.PIPE)
    for n in range(int(SURE_ * 60)): O.kare(n); p.stdin.write(O.nv12())
    p.stdin.close(); print('bitti', p.wait(), len(F.L), 'katman', len(F.M), 'hareket')
