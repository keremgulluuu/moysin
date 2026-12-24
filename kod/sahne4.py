# 6: Kapak. Erime + isik sizmasi, deklansor, gercek kapak kuruluyor, katmanlarina ayriliyor, duvarda digerlerinin yanina gidiyor
import cv2
from sahne3 import *
SARI, KIRMIZI = renk('FFD23F'), renk('E5322D')

def adam_kes(kare, pay=40):                                      # kesilmis kisi + beyaz kesim cizgisi (kenarlara pay)
    m = np.load(KR + 'adam.npy', mmap_mode='r')[kare]; f = np.zeros((1064 + pay, 920 + 2 * pay, 4), 'u1'); f[pay:, pay:-pay] = m; e = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
    u = cv2.copyMakeBorder((f[..., 3] > 90).astype('u1') * 255, 0, 30, 0, 0, cv2.BORDER_REPLICATE); u = cv2.GaussianBlur(cv2.dilate(cv2.morphologyEx(u, cv2.MORPH_CLOSE, e(15)), e(27)), (0, 0), 2.2); return f, np.clip((u.astype('f4') - 128) * 2.6 + 128, 0, 255).astype('u1')[:-30]

def kalin(F, par, metin, boy, x, y, rn, yan, o, n=9, der=.085, hiza=0, ara=-.012, **k):        # kapak yazisi: gercek kalinlikli harf
    s = Yazi(F, par, metin, DAR, boy, x, y, rn, hiza, ara, o=o, **k); s.yan = []
    for h in s.h:
        for i in range(n, 0, -1): f = i / n; s.yan.append(K(F, par=h, mod=3, tex=h.tex, w=h.w, h=h.h, ax=h.ax, ay=h.ay, x=boy * der * .62 * f, y=boy * der * f, z=boy * .10 * f, renk=tuple(c * (1 - .38 * f) for c in yan), o=o - .5 - f * .01))
        K(F, par=h, mod=3, tex=h.tex, w=h.w, h=h.h, ax=h.ax, ay=h.ay, x=boy * .09, y=boy * .13, z=boy * .11, renk=SIYAH, a=.38, bl=boy * .06, o=o - .8)
    return s

VAR = [  # zemin1, zemin2, yazi rengi, yan renk, bant, bant yazisi, satir1, satir2, kare, ters
    ('2B4BD8', '4E76FF', 'FFFFFF', '0B1650', 'FFD23F', '141413', 'SADECE', 'YAZ', 84, 0), ('F2B51D', 'FFCF4D', '141413', '7A4E00', '141413', 'FFD23F', 'TEK', 'CÜMLE', 156, 1), ('1F8A5B', '39B37C', 'FFFFFF', '083D26', 'FFFFFF', '0E5B39', 'HEPSİ', 'BİR ARADA', 12, 0),
    ('6A35C9', '8F5BF0', 'FFFFFF', '260A5C', '27E0D8', '141413', 'PROGRAM', 'YOK', 216, 1), ('C92B2B', 'E9524A', 'FFFFFF', '4F0707', 'FFFFFF', 'C92B2B', '30', 'SANİYE', 240, 0), ('16181D', '2A2F3A', 'FFD23F', '5B4300', 'D97757', 'FFFFFF', 'ARTIK', 'KOLAY', 60, 1),
    ('E9E2D0', 'F7F2E6', '141413', 'B9AE94', 'D97757', 'FFFFFF', 'TEK', 'ARAÇ', 84, 0), ('0E7C86', '1BA6B0', 'FFFFFF', '033A40', 'FFD23F', '141413', '4 YERİNE', 'BİR', 240, 1), ('E86BA0', 'F593BD', 'FFFFFF', '7A1D47', '141413', 'FFFFFF', 'HIZLI', 'KURGU', 168, 0),
    ('D97757', 'EE9A72', '141413', '7A2F16', 'FFFFFF', '141413', 'YAZ', 'GÖNDER', 72, 1), ('3A5A2A', '5E8546', 'FFFFFF', '14260B', 'FFD23F', '141413', 'YENİ', 'YÖNTEM', 156, 0), ('101A4A', '2437A0', 'FFFFFF', '050A24', 'E5322D', 'FFFFFF', 'KURGU', 'KOLAY', 12, 1)]
def kart_sabit(F, par, v):
    z1, z2, yr, yn, bn, by_, s1, s2, kare, ters = v; q = -1 if ters else 1; K(F, par=par, mod=7, w=1920, h=1080, renk=renk(z1), uv=(*renk(z2), 18), p1=430 * q, p2=-60, o=0); hale(F, par, 430 * q, -80, 1500, renk(z2), .55, o=1)
    ad, ak = f'vk{kare}', f'vm{kare}'; F.D[ad], F.D[ak] = (lambda: adam_kes(kare)[0]), (lambda: adam_kes(kare)[1]); w, h = 1000 * 1.0, 1104 * 1.0; uv = (1, 0, 0, 1) if ters else (0, 0, 1, 1); g = K(F, par=par, x=450 * q, y=542, o=10)
    K(F, par=g, mod=3, tex=ak, w=w, h=h, ay=1., uv=uv, renk=SIYAH, a=.45, bl=26, x=18, y=14, o=9); K(F, par=g, mod=3, tex=ak, w=w, h=h, ay=1., uv=uv, renk=BEYAZ, o=10); K(F, par=g, mod=0, tex=ad, w=w, h=h, ay=1., uv=uv, o=11)
    X = -880 if not ters else 110; en = 800
    b1 = 100 * en / dizgi(DAR, 100, s1, -.012)[1]; b1 = min(b1, 470); kalin(F, par, s1, b1, X, -150, renk(yr), renk(yn), 20); b2 = min(100 * (en - 80) / dizgi(DAR, 100, s2, -.005)[1], 330); e2 = dizgi(DAR, b2, s2, -.005)[1]; yy = -150 + b1 * .36 + b2 * .50 + 40
    r = K(F, par=par, x=X + e2 / 2 + 34, y=yy, rz=-2.6, o=21); K(F, par=r, mod=1, w=e2 + 80, h=b2 * .98, r=14, p1=24, y=16, renk=SIYAH, a=.45, o=20.5); K(F, par=r, mod=2, w=e2 + 80, h=b2 * .98, r=14, renk=renk(bn), o=21); Yazi(F, r, s2, DAR, b2, ara=-.005, rn=renk(by_), o=22)
if __name__ == '__main__':                                       # duvardaki oteki kapaklar
    F = Film(); dok_uret(F)
    for i, v in enumerate(VAR): g, c = F.sahne(f'k{i}', i, i + 1); kart_sabit(F, g, v)
    F.isi = lambda t: .03; O = Oynat(F, 1536, 864, 8, 8); S = Image.new('RGB', (4 * 480, 3 * 270))
    for i in range(len(VAR)): O.kare(i * 60, i + .5); im = Image.fromarray(O.rgb()).resize((768, 432), Image.LANCZOS); im.save(DK + f'kv_{i:02d}.png', compress_level=1); S.paste(im.resize((480, 270), Image.LANCZOS), ((i % 4) * 480, i // 4 * 270))
    S.save('../cikti/kapaklar.jpg', quality=90)
