# Satış Analizi

BLP5111 Programlama Temelleri ve Algoritma dersi final ödevi için yaptığım proje.

Program `satislar.txt` dosyasındaki satış kayıtlarını okuyor. Toplam ciroyu, ortalama satışı, en yüksek ve en düşük satışı hesaplıyor, ürünlerin toplam adedini çıkarıyor. Sonucu yıldızlı bir grafikle gösterip `rapor.txt` dosyasına da yazıyor.

Hazırlayan: Efe Taha Baltaoğlu

## Dosyalar

- `satis_analiz.py`: ana program
- `satislar.txt`: satış verisi
- `sozde_kod.txt`: numaralı sözde kod
- `akis_semasi.png`: ana akış şeması
- `akis_semasi_sirala.png`: `sirala()` fonksiyonunun akış şeması
- `rapor.txt`: program çalışınca oluşan rapor

## Veri biçimi

`satislar.txt` içinde her satır şöyle yazılı:

```
tarih,ürün,adet,birim_fiyat
2026-12-01,Klavye,3,450
```

## Biraz detay

Ürünleri `sort()` kullanmadan kendi yazdığım sıralamayla en çok satandan başlayarak diziyorum. Yıldızlı grafikte her `*` 5 adet. Menüde raporu göster, en çok satan ürünü göster ve çıkış var, yanlış seçimde uyarı veriyor. Üç fonksiyon var: `dosya_oku()`, `sirala()` ve `rapor_yaz()`.

## Çalıştırma

`satis_analiz.py` ile `satislar.txt` aynı klasörde olmalı. Sonra:

```
python satis_analiz.py
```

Python 3 yeterli, ek kütüphane gerekmiyor.

## Örnek çıktı

```
Rapor rapor.txt dosyasına yazıldı.

1) Raporu göster
2) En çok satan ürünü göster
3) Çıkış
Seçiminiz: 1
Toplam ciro: 76350
Ortalama satış: 2385.9375
En yüksek satış: 12600
En düşük satış: 450
En çok satan ürünler (her * = 5 adet):
USB Bellek  50  **********
Mouse       30  ******
Kulaklik    20  ****
Klavye      17  ***
Webcam       9  *
Monitor      8  *
```