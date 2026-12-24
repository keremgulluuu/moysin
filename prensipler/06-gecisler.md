# Geçişler

Beş temel geçiş vardır, gerisi bunların birleşimidir. Filmde beşi de var ve hiçbiri tek başına değil.

| Geçiş | Filmdeki yeri | Nasıl |
|---|---|---|
| Zoom | 10,8-11,25 ve 25,8-26,25 | Bir ögenin rengi ekranı doldurur, sonraki sahnenin zemini olur |
| Çarpma | 11,25, 22,97, 28,13 | Yaklaşma son kareye kadar sürer, vuruş ilk karede |
| Kaydırma | 14,8-15,4 | Üç renkte altı şerit basamaklı gelir |
| Silme | 18,0-19,0 | Dev top iki sahnenin sınırını kapatarak geçer |
| Erime | 21,8-23,0 | Işık sızıntısıyla, iki sahne de hareket ederken |

## Zoom
- Hedef bir renk alanı olsun: gönder tuşu, "T" harfinin gövdesi. Çapayı tam oraya koy.
- Eğri `cik+`: 0,92-1,0 sn, vuruşta biter. Tuşta 56 kat, "T" harfinde 99 kat büyür. Yanında 14-24 derece dönüş.
- Yeni sahne aynı renkle başlar ve hareketi sürdürür: zoom'un çıkış eğrisi yeni sahnenin giriş eğrisine bağlanır, ikisi tek hareket gibi görünür.
- Zoom dururken geçme. Renk ekranı doldurduğu anda hâlâ hareket ediyor olmalı.

## Çarpma
- **Hazırlık:** eski sahne çıkış eğrisiyle büyür ya da geri çekilir, son kareye kadar durmaz.
- **Vuruş:** yeni sahnenin ilk karesinde beyaz parlama, sarsıntı, halka, parçacık ve ses birlikte gelir.
- İki kare bile gecikirse etki kaybolur.
- Sarsıntıda kenar boşluğu görünmesin: zemini ekrandan büyük tut ya da sahneyi biraz büyüt.

## Kaydırma
- Şerit başına 26 ms, renk katmanı başına 65-70 ms gecikme; 0,78 sn, `gir`.
- Eski sahne de aynı anda aynı yöne 900 px sürüklenir, durup ezilmez.
- Yeni sahne eskinin üstüne gelebilir ya da eski kayıp altındakini açabilir.

## Silme
- Silen şey geçiş boyunca ekranın **hem üstüne hem altına değmeli**. Topun çapı 1.600 px, ekran yüksekliği 1.080.
- Sahne sınırı silen şeyin ortasında kalır, hiç görünmez.
- Eski sahnedeki harfler ve simge, top onlara değdiği anda savrulur; yeni sahnenin harfleri topun peşinden sürüklenir.
- Bir videoda bir, en çok iki kez kullan.

## Erime
- Eski katmanları tek tek soldurma. Sahnenin tamamını bir bütün olarak erit.
- Aynı yerde duran ortak bir şey bırak: kişi iki sahnede aynı yerde, başlık "Alt / yazı"dan "Ka / pak"a aynı aralıkta erir.
- Işık sızıntısı ekleme (toplama) kipinde üste konur.

## Eğriler birbirine bağlanır
Eski sahne çıkış, yeni sahne giriş eğrisiyle hareket eder. İkisi yan yana konunca tek bir ara hareketi olur; geçişin dikişsiz görünmesinin nedeni budur.
