def dosya_oku(dosya_adi):
    # sözde kod 2-4
    satirlar = []
    try:
        dosya = open(dosya_adi, "r", encoding="utf-8")
        for satir in dosya:
            parcalar = satir.strip().split(",")
            satirlar.append(parcalar)
        dosya.close()
    except FileNotFoundError:
        print("Dosya bulunamadı")
    return satirlar


def sirala(urunler, adetler):
    # sözde kod 5-9, sort() kullanmadım
    for i in range(len(adetler)):
        for j in range(i + 1, len(adetler)):
            if adetler[j] > adetler[i]:
                adetler[i], adetler[j] = adetler[j], adetler[i]
                urunler[i], urunler[j] = urunler[j], urunler[i]
    return urunler, adetler


def rapor_yaz(satir_listesi, dosya_adi):
    # sözde kod 10-11
    dosya = open(dosya_adi, "w", encoding="utf-8")
    for satir in satir_listesi:
        dosya.write(satir + "\n")
    dosya.close()


satirlar = dosya_oku("satislar.txt")  # sözde kod 12

if len(satirlar) > 0:
    toplam_ciro = 0
    urunler = []
    adetler = []
    en_yuksek = 0
    en_dusuk = None

    # sözde kod 14-17
    for s in satirlar:
        urun = s[1]
        adet = int(s[2])
        fiyat = int(s[3])
        tutar = adet * fiyat
        toplam_ciro = toplam_ciro + adet * fiyat

        # aynı ürün tekrar gelirse yeni satır açmıyorum, adedi üstüne ekliyorum
        if urun in urunler:
            yer = urunler.index(urun)
            adetler[yer] = adetler[yer] + adet
        else:
            urunler.append(urun)
            adetler.append(adet)

        if tutar > en_yuksek:
            en_yuksek = tutar
        # en_dusuk'ü None ile başlattım, 0 olsa hiç değişmezdi
        if en_dusuk is None or tutar < en_dusuk:
            en_dusuk = tutar

    # sözde kod 18, günlük değil satır başına ortalama
    ortalama = toplam_ciro / len(satirlar)

    # sözde kod 19
    urunler, adetler = sirala(urunler, adetler)

    # sözde kod 20
    rapor = []
    rapor.append("Toplam ciro: " + str(toplam_ciro))
    rapor.append("Ortalama satış: " + str(ortalama))
    rapor.append("En yüksek satış: " + str(en_yuksek))
    rapor.append("En düşük satış: " + str(en_dusuk))
    rapor.append("En çok satan ürünler (her * = 5 adet):")
    for k in range(len(urunler)):
        # // 5 yüzünden 8 adet olan ürün 1 yıldız alıyor
        rapor.append(
            urunler[k].ljust(11)
            + str(adetler[k]).rjust(3)
            + "  "
            + "*" * (adetler[k] // 5)
        )

    # sözde kod 21
    rapor_yaz(rapor, "rapor.txt")
    print("Rapor rapor.txt dosyasına yazıldı.")

    # sözde kod 22-25
    secim = ""
    while secim != "3":
        print()
        print("1) Raporu göster")
        print("2) En çok satan ürünü göster")
        print("3) Çıkış")
        secim = input("Seçiminiz: ")

        if secim == "1":
            for satir in rapor:
                print(satir)
        elif secim == "2":
            print("En çok satan ürün:", urunler[0], "-", adetler[0], "adet")
        elif secim == "3":
            print("Çıkılıyor...")
        else:
            print("Geçersiz seçim, lütfen 1, 2 veya 3 yazın.")