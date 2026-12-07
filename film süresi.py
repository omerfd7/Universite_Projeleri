saat = int(input("Başlangıç saati (0-23): "))
dakika = int(input("Başlangıç dakikası (0-59): "))
sure = int(input("Film süresi (dakika): "))

toplam_dakika = dakika + sure
ekstra_saat = toplam_dakika // 60
yeni_dakika = toplam_dakika % 60

yeni_saat = (saat + ekstra_saat) % 24

print(f"Bitiş Saati: {yeni_saat:02d}:{yeni_dakika:02d}")