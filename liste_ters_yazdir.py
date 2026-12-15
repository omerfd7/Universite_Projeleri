sayilar = []

# Kullanıcıdan 5 sayı alma
for i in range(5):
    sayi = int(input(f"{i + 1}. sayıyı girin: "))
    sayilar.append(sayi)

# Önce girildiği sırayla yazdırma
print("Girildiği sırayla:", sayilar)

# Sonra tersten yazdırma
print("Tersten sıralanmış hali:", sayilar[::-1])