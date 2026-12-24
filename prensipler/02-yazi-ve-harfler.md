# Yazı ve harfler

Yazı hiçbir zaman tek parça gelmez. Her harf ayrı katmandır: kendi girişi, dönüşü, titremesi ve çarpma tepkisi vardır. Filmde 589 harf katmanı var; hareket eden bir harfte ortalama 4 hareket üst üste biner.

## 1. Harfler sırayla gelir
| Yazı | Harf arası | Giriş süresi |
|---|---|---|
| Hızlı komut yazısı ("Hareketlendir.", "Kapak yap.") | 16-18 ms | 0,55-0,65 sn |
| Sakin cümle ("Tek bir video için", "Ya da sadece yaz.") | 20-22 ms | 0,8-0,85 sn |
| Büyük başlık ("Kurgu", "Claude", "Altyazı") | 26-36 ms | 0,70-0,85 sn |
| Kapanış cümlesi | 12-14 ms | 0,60 sn |

Kelimeler arasında 0,1-0,4 sn olur, varsa konuşmanın vurgusuna göre ayarlanır. Bütün kelimeler eşit arayla gelmez.

## 2. Her harf dönerek yerleşir
Harf yolunu alırken aynı anda döner ve düz hâline oturur. Kullanılan açılar:

| Açı | Yazı |
|---|---|
| 9° | "Tek bir video için" (aşağıdan, 150 piksel) |
| 14° | "Kes." (aşağıdan, 330 piksel) |
| -16° ve +14°, **bir harf sola bir harf sağa** | "Hareket" (aşağıdan, 620 piksel) |
| 24° | "Altyazı" (yandan, 330 piksel) |
| -28° | "Kurgu" (simgenin içinden çıkar, ölçek 0,55'ten 1'e) |
| -35° | "Claude" (simgenin içinden çıkar, ölçek 0,40'tan 1'e) |

Kural: küçük yazıda 5-10, büyük başlıkta 14-35 derece. Harfleri dönüşümlü sağa ve sola yatırmak en canlı sonucu verir.

## 3. Yerleşen harf durmaz, sağa sola sallanır
Her harf kendi fazında üç sinüsün toplamıyla kıpırdar. Fazlar farklı olduğu için harfler aynı anda aynı yöne gitmez.

```
sallanma(t) = 0,55 × [ sin(5,3t + f1) + 0,6 sin(9,1t + f2) + 0,35 sin(15,7t + f3) ]
```

| Yazı boyu | Konum | Dönüş |
|---|---|---|
| Kapanış alt yazısı (92 px) | 0,7 px | 0,10° |
| Başlık (300-430 px) | 1,2-1,4 px | 0,15-0,25° |
| Gerçek görüntü üstündeki yazı | 1,6 px | 0,35° |

Değer konumda x ve y'ye, dönüşte açıya ayrı ayrı uygulanır. Göz tek tek fark etmez ama yazı canlı kalır. Fark edilmesi istenirse dönüşü 1-2 dereceye çıkar.

## 4. Harflerden dalga geçer
- **"Hareketlendir.":** harf arası 26 ms. Her harf yazı boyunun 0,30'u kadar yükselip iner, 0,46 sn.
- **"Hareket":** harf arası 40 ms. 74 piksel yukarı 0,20 sn, aşağı 0,26 sn; aynı anda **7 derece döner ve geri gelir**.
- Eğri `yum`: gidiş ve dönüş ayrı iki harekettir.

## 5. Harf çarpmaya tepki verir
Top "Hareket" yazısının her harfine yarım vuruşta bir çarpar. Çarpılan harf 26 piksel çöker, %17 ezilir ve titreyerek düzelir; komşusu etkilenmez.

## 6. Yazı anlamını yapar
| Yazı | Ne yapar |
|---|---|
| "Kes." | Işıklı bıçak geçer; üst ve alt yarı ters yöne kayar (-26 / +30 px, -1,6° / +0,9°) |
| "Hareketlendir." | Dalgalanır |
| "Altyazı ekle." | İkinci kelime sarı altyazı kutusu olarak jöleyle patlar |
| "Kapak yap." | Tasarım programındaki gibi seçim çerçevesiyle büyütülür |
| "Alt / yazı" | Ortadan ayrılır, 500 px boşluk açar, arasından kişi çıkar |
| "TEK" | Yukarıdan düşer, altındaki simgeyi ezer |

## 7. Kelime kelime altyazı
- Kelime söylenmeden 30 ms önce başlar: 52 px aşağıdan, ölçek 1,25'ten 1'e, 0,30-0,34 sn, harf arası 8 ms.
- Kutu yeni kelime kadar genişler ve yazı kendini ortalar (0,34 sn).
- Vurgu kutusu yeni kelimeye kayarken boyu %28 ezilir, sonra jöleyle açılır.
- Satır değişiminde eski satır 92 px yukarı bulanıklaşarak gider, yenisi alttan gelir, 0,21 sn.

## 8. Çıkış
Yazı geldiği yönü bozmadan çıkar: sağdan girdiyse sola fırlar. Hızlı sahnede satırın tamamı 0,5 sn'de gider ve 0,36 sn'de 14 px bulanıklaşır. Büyük başlıkta ("Kapak") harfler 20 ms arayla iki yana ayrılır, 16 derece dönerek çıkar, 0,56 sn.

## Koddaki karşılıkları (`kod/araclar.py`, `Yazi`)
`sok` bulanıktan nete giriş, `pat` jöleyle patlama, `yuksel` maskenin ardından yükselme, `dalga` harf dalgası, `cik` harf harf çıkış, `el=(px, derece)` sürekli sallanma.
