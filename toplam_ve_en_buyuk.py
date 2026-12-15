girdi = input("Aralarında boşluk bırakarak sayıları girin (örn: 4 9 2 7): ")

# Boşluklardan bölüp her parçayı tam sayıya çevirerek listeye atma
sayilar = [int(x) for x in girdi.split()]

if sayilar:
    print("Toplam:", sum(sayilar))
    print("En büyük:", max(sayilar))
else:
    print("Herhangi bir sayı girilmedi.")