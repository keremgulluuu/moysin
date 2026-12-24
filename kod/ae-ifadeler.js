// moyşın: After Effects ifadeleri. Her blok ayrı bir özelliğe yapıştırılır.
// Formüller filmin motoruyla aynıdır (motor.py). After Effects içinde henüz denenmedi.

// 1) Üç eğri. u: 0-1 arası ilerleme. Sertlik k: yumuşak 6, standart 9, sert 13 (ara için 5.5, 9, 13)
function gir(u, k) { return (1 - Math.pow(2, -k * u)) / (1 - Math.pow(2, -k)); }
function cik(u, k) { return 1 - gir(1 - u, k); }
function ara(u, k) { function e(q) { return (Math.pow(2, k * q) - 1) / (Math.pow(2, k) - 1); } return u < .5 ? e(2 * u) / 2 : 1 - e(2 - 2 * u) / 2; }

// 2) Jöle. standart z = 7, w = 13; sert z = 5.5, w = 17
function yay(u, z, w) { return 1 - Math.exp(-z * u) * Math.cos(w * u) * (1 - Math.pow(u, 6)); }

// 3) Sürekli sallanma. f: her harf ya da katman için farklı sayı
function salla(t, f) { return .55 * (Math.sin(t * 5.3 + f) + .6 * Math.sin(t * 9.1 + f * 1.7) + .35 * Math.sin(t * 15.7 + f * 2.3)); }

// 4) Sönen sarsıntı. t0: vuruş anı, d: süre, g: piksel, h: Hz
function sars(t, t0, d, g, h) { var y = Math.max(0, Math.min(1, (t - t0) / d)); return t < t0 || y >= 1 ? 0 : Math.pow(1 - y, 2.2) * g * Math.sin(6.283 * h * (t - t0)); }

/* KULLANIM (ilgili işlevi ifadenin başına kopyala)

Harfler sağa sola sallansın:
  Text > Animate > Rotation = 0.25, Based On: Characters. Range Selector'ı sil, Expression Selector ekle, Amount:
    salla(time, textIndex * 2.4) * 100

Katmana giriş eklemek, var olan anahtar karelerin üstüne (Position):
    t0 = 1.0; d = 0.8; u = clamp((time - t0) / d, 0, 1);
    value + [0, 150 * (1 - gir(u, 9))]

Jöleli belirme (Scale; boy 35 ms geç):
    t0 = 1.0; d = 0.6; ux = clamp((time - t0) / d, 0, 1); uy = clamp((time - t0 - 0.035) / d, 0, 1);
    [value[0] * Math.max(0.01, yay(ux, 7, 13)), value[1] * Math.max(0.01, yay(uy, 7, 13))]

Vuruşta sarsıntı (Position):
    value + [sars(time, 2.0, 0.5, 15, 13), 0.8 * sars(time, 2.0, 0.5, 15, 14.7)]
*/
