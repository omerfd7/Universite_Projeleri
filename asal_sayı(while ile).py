sayi = int(input("Bir sayı girin: "))
asal = True
if sayi <= 1:
    asal = False
else:
    i = 2
    while i < sayi:
        if sayi % i == 0:
            asal = False
            break
        i += 1
if asal:
    print(f"{sayi} bir asal sayıdır.")
else:
    print(f"{sayi} bir asal sayı değildir.")
