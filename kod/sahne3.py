# 5: Altyazi. Dev topun arkasindan acilir; adam basligi ikiye ayirir; altyazi, .srt ve dil listesi ayni vurusta ilerler
import json
from sahne2 import *
from yazilar import DUVAR, DIL, TR
OLC = json.load(open(DK + 'yazilar.json')); DUR = B(48); AH = 1010; AW = AH * 920 / 1064; AX, AY = -36, 566
def kam(k): return k.har('s', B(39.6), B(50.4), 1, 1.055, 'yum')                       # iki sahnede ayni agir yaklasma
def yarik(y, n, ax, bos): sol, sag = y.h[:n], y.h[n:]; a = max(h.baz[0] + h.w / 2 for h in sol); b = min(h.baz[0] - h.w / 2 for h in sag); return sol, sag, ax - bos / 2 - a, ax + bos / 2 - b

def altyazi(F):
    t0, t1, xa, xb_, BR = F.silme; g, c = F.sahne('alt', t0, B(47.75), 5); c.har('c2', t0, t1, xa / 1920 - .5, xb_ / 1920 - .5, 'yum'); kk = kam(K(F, par=g))
    tam(F, g, renk('A6BB85'), renk('5E7746'), 1.05, tit=.003); hale(F, g, -520, -420, 1900, renk('F3FFD9'), .30); K(F, par=g, mod=0, tex='vinyet', w=2050, h=1160, o=-10, a=.42)
    # dil duvari: 26 dilde "altyazi", satirlar ters yonlere akar
    r = np.random.default_rng(8); W_ = {}; koyu = renk('3C5129')
    for i in range(9):
        x = -1500 - r.uniform(0, 200); sira = r.permutation(26); v = (52 + 14 * (i % 3)) * (1 if i % 2 else -1); st = K(F, par=g, y=-512 + i * 129, akis=(v, 0, 0, 0), o=-30)
        for j in range(12):
            n = int(sira[j]); w, h, dy = OLC[f'd_{n:02d}']; q = .92
            if x > 1500: break
            k = K(F, par=st, mod=3, tex=tx(F, f'd_{n:02d}'), w=w * q, h=h * q, x=x + w * q / 2, y=dy * q * .8, renk=koyu, a=.30, o=-30, bl=1.6); W_.setdefault(n, []).append(k); x += w * q + 58
    # baslik: top gecerken harfler pesinden suruklenir
    y = Yazi(F, kk, 'Altyazı', SERIF, 322, 0, -176, ara=-.012, o=20, rn=ACIK, golge=.30, el=(1.3, .15))
    for i, h in enumerate(y.h): t = B(39.42) + i * .036; h.gir('x', t, .85, 330, 0, 'gir').gir('rz', t, .85, 24, 0, 'gir').gir('y', t, .7, -46, 0, 'gir')
    # adam: alttan girer, "Alt" ile "yazi" arasini acar
    ta = B(40.62); sol, sag, dl, dr = yarik(y, 3, AX, 500); y.g.ara('s', B(41.02), .62, 1.30, 1, 'ara-')
    for hs, d_ in ((sol, dl), (sag, dr)): [h.ara('x', B(41.02) + abs(i - (2 if hs is sol else 0)) * .014, .60, 0, d_, 'ara-') for i, h in enumerate(hs)]
    vid(F, 'v_adam', 'adam', DUR - 240 / 59.94, 0, 1, 59.94); A = K(F, par=kk, x=AX, y=AY, t0=ta, o=30); A.gir('y', ta, 1.0, 1180, 0, 'gir').gir('rz', ta, 1.15, 5, 0, 'gir').gir('s', ta, 1.1, .90, 1, 'gir')
    K(F, par=A, mod=0, tex='v_adam', w=AW, h=AH, ay=1., x=30, y=16, rk=2., renk=SIYAH, a=.42, bl=30, o=29); K(F, par=A, mod=0, tex='v_adam', w=AW, h=AH, ay=1., o=30)
    # altyazi kutusu: her kelimede buyur ve kendini ortalar
    al = K(F, par=kk, y=366, o=60, el=(1.3, .15), t0=B(41.4)); BY, PD = 126, 40; ig = K(F, par=al); s = Yazi(F, ig, 'Altyazıyı da Claude yazıyor.', SANS, 82, hiza=0, ara=-.032, o=64); [h.baz.__setitem__(0, h.baz[0] + n * 15) for n, w in enumerate(s.kel) for h in w]; sag_ = [w[-1].baz[0] + w[-1].w / 2 for w in s.kel]; sol_ = [w[0].baz[0] - w[0].w / 2 for w in s.kel]; T = [B(b) for _, b in TR]
    ig.baz[0] = -sag_[0] / 2; kt = K(F, par=al, mod=2, w=sag_[0] + 2 * PD, h=BY, r=30, renk=MURK, a=.95, o=61); kc = K(F, par=al, mod=4, w=sag_[0] + 2 * PD, h=BY, r=30, p1=1.8, renk=BEYAZ, a=.18, o=61.2); kg = K(F, par=al, mod=1, w=sag_[0] + 2 * PD, h=BY, r=30, p1=26, y=20, renk=(.06, .09, .03), a=.5, o=60)
    KU = (kt, kc, kg); al.pop(T[0] - .05, .5, 'yay', .3, .03); hp = K(F, par=ig, mod=2, w=sag_[0] - sol_[0] + 32, h=94, r=20, x=(sol_[0] + sag_[0]) / 2, renk=MERCAN, o=62)
    for n, (w, t) in enumerate(zip(s.kel, T)):
        for i, h in enumerate(w): h.t0 = t - .03; h.gir('y', t - .03 + i * .008, .30, 52, 0, 'gir').gir('a', t - .03 + i * .008, .16, 0, 1, 'gir-').gir('s', t - .03 + i * .008, .34, 1.25, 1, 'gir')
        if n:
            d_ = sag_[n] - sag_[n - 1]; ig.gir('x', t - .035, .34, 0, -d_ / 2); [q.gir('r2', t - .035, .34, 0, d_) for q in KU]; hp.gir('x', t - .035, .32, 0, (sol_[n] + sag_[n] - sol_[n - 1] - sag_[n - 1]) / 2); hp.gir('r2', t - .035, .32, 0, (sag_[n] - sol_[n]) - (sag_[n - 1] - sol_[n - 1])); hp.har('sy', t - .035, t + .02, 1, .72, 'at'); hp.har('sy', t + .02, t + .34, 1, 1 / .72, 'yay')
    # diller: ayni kutuda satirlar yukari yuvarlanir, kutu her dile gore genisler
    TD = [B(q[3]) for q in DIL]; ON = sag_[-1]; ig.har('y', TD[0] - .05, TD[0] + .14, 0, -92, 'gir'); ig.har('a', TD[0] - .05, TD[0] + .06, 1, 0, 'gir-'); ig.har('bl', TD[0] - .05, TD[0] + .08, 0, 12, 'gir-')
    for n, (ad, m, _, _) in enumerate(DIL):
        t = TD[n]; w = OLC['c_' + ad][0]; so = TD[n + 1] if n + 1 < len(DIL) else B(47.12); k = K(F, par=al, mod=0, tex=tx(F, 'c_' + ad), w=w, h=150, o=65, t0=t - .05, t1=so + .14); k.har('y', t - .05, t + .16, 92, 0, 'gir').har('a', t - .05, t + .05, 0, 1, 'gir-').har('bl', t - .05, t + .09, 12, 0, 'gir-')
        if n + 1 < len(DIL): k.har('y', so - .05, so + .14, 0, -92, 'gir').har('a', so - .05, so + .06, 1, 0, 'gir-').har('bl', so - .05, so + .08, 0, 12, 'gir-')
        [q.gir('r2', t - .05, .26, 0, w - ON) for q in KU]; ON = w; al.vur('s', t, .05, .22)
        nd = {'en': 1, 'es': 2, 'ja': 8, 'ar': 10, 'fr': 3, 'ko': 9, 'de': 4, 'hi': 11, 'ru': 7}[ad]
        for q in W_.get(nd, []): q.vur('br', t, .75, .6, 'gir-'); q.vur('a', t, 1.7, .6, 'gir-')
    for q in W_.get(0, []): q.vur('br', T[0], .75, .8, 'gir-'); q.vur('a', T[0], 1.7, .8, 'gir-')
    al.cik('s', B(47.3), .34, .01, 1, 'cik-').cik('y', B(47.3), .34, 90, 0, 'cik-')
    # .srt dosyasi: her altyaziyla bir kayit yukari
    q_ = .94; sp = K(F, par=kk, x=-690, y=150, o=40, el=(2.2, .3), ry=17, rx=3, rz=-2, sx=q_, sy=q_, t0=B(41.2)); sp.gir('x', B(41.22), .95, -640, 0).gir('ry', B(41.22), .95, -70, 0); H_ = 62 + 288 + 12; K(F, par=sp, mod=1, w=450, h=H_ - 6, r=22, p1=30, y=26, renk=(.05, .08, .02), a=.5, o=39, z=4); K(F, par=sp, mod=2, w=460, h=H_, r=22, renk=ACIK, o=40)
    K(F, par=sp, mod=2, w=446, h=84, r=12, y=-H_ / 2 + 62 + 240 + 2, renk=MERCAN, a=.13, o=40.5); cb = K(F, par=sp, mod=2, w=6, h=66, r=3, x=-216, y=-H_ / 2 + 62 + 240 + 2, renk=MERCAN, o=42)
    K(F, par=sp, mod=0, tex=tx(F, 'p_srt_ust'), w=460, h=62, y=-H_ / 2 + 31, o=43); sr = K(F, par=sp, mod=0, tex=tx(F, 'p_srt'), w=460, h=288, y=-H_ / 2 + 62 + 144, uv=(0, 0, 1, 3 / 16), o=41)
    for t in T + TD: sr.gir('v', t - .04, .26, 0, 1 / 16); cb.har('sy', t - .04, t + .02, 1, .3, 'at'); cb.har('sy', t + .02, t + .3, 1, 1 / .3, 'yay')
    # dil listesi: secim ortada sabit, liste doner
    dl_ = K(F, par=kk, x=700, y=152, o=40, el=(2.2, .3), ry=-17, rx=3, rz=2, t0=B(43.1)); dl_.gir('x', B(43.12), .95, 640, 0).gir('ry', B(43.12), .95, 70, 0); K(F, par=dl_, mod=1, w=322, h=318, r=22, p1=30, y=26, renk=(.05, .08, .02), a=.5, o=39, z=4); K(F, par=dl_, mod=2, w=334, h=326, r=22, renk=ACIK, o=40)
    s1 = K(F, par=dl_, mod=0, tex=tx(F, 'p_dil'), w=320, h=310, uv=(0, 0, 1, 5 / 14), o=41); vr = K(F, par=dl_, mod=2, w=312, h=58, r=15, renk=MERCAN, o=42); s2 = K(F, par=dl_, mod=0, tex=tx(F, 'p_dilb'), w=320, h=58, uv=(0, (2 + 2 / 62) / 14, 1, (3 - 2 / 62) / 14), o=43); K(F, par=dl_, mod=0, tex=tx(F, 's_tik'), w=34, h=34, x=118, o=44)
    for t in TD: [q.gir('v', t - .04, .26, 0, 1 / 14) for q in (s1, s2)]; vr.har('sx', t - .04, t + .02, 1, .93, 'at'); vr.har('sx', t + .02, t + .3, 1, 1 / .93, 'yay')
    sp.cik('x', B(47.45), .55, -760).cik('ry', B(47.45), .55, -50); dl_.cik('x', B(47.45), .55, 760).cik('ry', B(47.45), .55, 50)
    c.har('a', B(46.95), B(47.7), 1, 0, 'yum'); F.baslik = (y.boy, sol, sag, dl, dr, y)
