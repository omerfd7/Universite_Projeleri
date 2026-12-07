tuketim_100km = float(input("Aracın 100 km'deki ortalama yakıt tüketimi (litre): "))
gidilecek_yol = float(input("Gidilecek toplam mesafe (km): "))
yakit_litre_fiyati = float(input("Yakıtın litre fiyatı (TL): "))

toplam_yakit = (gidilecek_yol / 100) * tuketim_100km
toplam_masraf = toplam_yakit * yakit_litre_fiyati

print("\n--- Yolculuk Hesaplama Sonuçları ---")
print(f"Gereken Toplam Yakıt: {toplam_yakit:.2f} litre")
print(f"Toplam Yakıt Masrafı: {toplam_masraf:.2f} TL")