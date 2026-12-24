# moyşın

"Tek Uygulama" filmindeki (30 saniye, 1440p, 60 fps) bütün hareket prensipleri. Temeli Kerem'in verdiği akıcı kurgu dersi (`11.txt`), sayılar filmin kodundan alındı.

Bir videoyu bu akıcılıkta yapmak için önce bu sayfayı, sonra işe uyan prensip dosyasını oku. Hazır değerler [07-tarifler.md](prensipler/07-tarifler.md) içinde.

> GitHub repo adında `ş` ve `ı` kabul etmediği için adres `moysin`.

## Tek cümlede
Ekrandaki hiçbir şey hiçbir an tam durmaz; her hareket çok hızlı başlayıp uzun uzun yerleşir, bir öncekinin üstüne biner ve en hızlı anını müziğin vuruşuna denk getirir.

## 16 temel kural
1. **Her an bir şey hareket eder.** Filmde saniyede ortalama 59 yeni hareket başlar, aynı anda ortalama 117 hareket sürer. 1.800 karenin hiçbiri bir öncekinin aynısı değildir.
2. **Harfler tek tek yaşar.** Yazı blok hâlinde gelmez. Her harf ayrı katmandır; 8-40 ms arayla gelir, dönerek yerleşir, yerleşince de hafifçe sağa sola sallanır.
3. **Üç hareket vardır:** giriş, çıkış, ara. Hangisi olduğunu bilmeden eğri seçme.
4. **Uzun ve keskin.** Süre uzun, hız tepesi dar olur. Başladığı ve bittiği an gözle seçilmez.
5. **Hareketler üst üste biner.** Biri bitmeden öteki başlar. Her hareket ayrı bir Transform gibi toplanır.
6. **Tek özellik oynatma.** Konumla birlikte dönüş, ölçek, bulanıklık ve opaklıktan en az biri daha değişir.
7. **Hareket bulanıklığı hep açık:** 360 derece.
8. **Ölçek 0'dan değil 1'den başlar.** Belirme jölelidir: en ve boy 35 ms arayla açılır, hedefi aşıp geri oturur.
9. **Kamera da durmaz.** Sahnenin tamamı hafif el titremesi ve ağır yaklaşma taşır.
10. **Zoom tam hedefe yapılır.** Çapa noktası hedefin üstüne konur.
11. **Tepe hız vuruşta.** Hareketin başı değil, en hızlı anı vuruşa gelir.
12. **Çarpan şeyin sonucu olur:** ezilme, sarsıntı, halka, parçacık, ses; hepsi aynı karede.
13. **Tek seferde tek yeni bilgi.** Okunacak şey 0,5-1 saniye kalır. Boğmak ancak bilerek yapılır.
14. **Derinlik kurulur:** önde ve arkada katman, gölge, ışıma, zıt renk, geride kalana bulanıklık.
15. **Hızlı, yavaş, hızlı.** Yoğun yerden sonra nefes gelir. Yön tutarlıdır, yalnızca vurgu için bozulur.
16. **Hareket bir şey anlatır.** "Kes." yazısı kesilir, "Hareketlendir." dalgalanır, "Altyazı" ikiye ayrılıp kişiye yer açar.

## Dosyalar
| Dosya | İçinde |
|---|---|
| [01-temel-hareket.md](prensipler/01-temel-hareket.md) | Üç hareket, eğriler, uzun ve keskin, üst üste bindirme, bulanıklık, jöle, fizik |
| [02-yazi-ve-harfler.md](prensipler/02-yazi-ve-harfler.md) | Harf harf giriş, dönüş, sallanma, dalga, yarılma, kesilme |
| [03-her-an-hareket.md](prensipler/03-her-an-hareket.md) | Ekranı hiç durdurmamanın yedi katmanı |
| [04-odak-ve-derinlik.md](prensipler/04-odak-ve-derinlik.md) | Yerleşim, göz takibi, okunma süresi, derinlik |
| [05-ritim-ve-ses.md](prensipler/05-ritim-ve-ses.md) | Vuruş ızgarası, hız dalgası, yön, ses eşlemesi |
| [06-gecisler.md](prensipler/06-gecisler.md) | Beş geçiş ve filmdeki değerleri |
| [07-tarifler.md](prensipler/07-tarifler.md) | 18 hazır hareket: kare şeridi, süre, mesafe, açı, eğri |
| [08-after-effects-premiere.md](prensipler/08-after-effects-premiere.md) | Aynı eğrilerin AE, Premiere ve CSS karşılığı |
| [09-kontrol-listesi.md](prensipler/09-kontrol-listesi.md) | Bitirmeden önce bakılacaklar ve bu filmde düzeltilen hatalar |

`ornekler/film.mp4` filmin kendisi (1080p). `kod/` filmi çizen motor ve sahneler. Kendi başına çalışan küçük örnek:

```
pip install -r kod/requirements.txt
cd kod
python ornek.py
```

Çıktı `ornekler/ornek.mp4` olur. ffmpeg ve NVIDIA ekran kartı gerekir (motor NVIDIA uzantıları kullanır). `sahne*.py`, `film.py`, `render.py`, `muzik.py` ve `ses_listesi.py` okumak içindir: görüntü, simge ve sesleri film klasöründe durduğu için burada tek başına çalışmaz.
