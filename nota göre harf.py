not_degeri = float(input("Lütfen notunuzu girin (0-100 arası): "))

if not_degeri > 100 or not_degeri < 0:
    harf = "Geçersiz Not (Not 0 ile 100 arasında olmalıdır!)"
elif not_degeri >= 90:
    harf = "AA"
elif not_degeri >= 85:
    harf = "BA"
elif not_degeri >= 80:
    harf = "BB"
elif not_degeri >= 75:
    harf = "CB"
elif not_degeri >= 70:
    harf = "CC"
elif not_degeri >= 65:
    harf = "DC"
elif not_degeri >= 60:
    harf = "DD"
elif not_degeri >= 50:
    harf = "FD"
else:
    harf = "FF"

print("Sonuç:", harf)