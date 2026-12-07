Asansör_kapasitesi = 630

kisi_sayisi = int(input("Kişi sayısını giriniz: "))
ortalama_kilo = float(input("Ortalama kiloyu giriniz: "))

toplam_agirlik = kisi_sayisi * ortalama_kilo

if toplam_agirlik <= Asansör_kapasitesi:
    print(f"Asansör hareket edebilir. Toplam ağırlık: {toplam_agirlik} kg.")
else:
    print(f"Asansör HAREKET EDEMEZ! Kapasite aşıldı. Toplam ağırlık: {toplam_agirlik} kg (Maks: {MAX_KAPASITE} kg).")