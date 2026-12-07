en = float(input("Akvaryumun enini girin (cm): "))
boy = float(input("Akvaryumun boyunu girin (cm): "))
yukseklik = float(input("Akvaryumun yüksekliğini girin (cm): "))

hacim_cm3 = en * boy * yukseklik

toplam_litre = hacim_cm3 / 1000

degisim_litre = toplam_litre * 0.25

print(f"Toplam Su Hacmi: {toplam_litre:.2f} litre")
print(f"Her Hafta Değiştirilmesi Gereken Miktar (%25): {degisim_litre:.2f} litre")