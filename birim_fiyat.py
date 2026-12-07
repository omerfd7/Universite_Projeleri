boyut = "orta"

match boyut:
    case "küçük":
        birim_fiyat = 5
    case "orta":
        birim_fiyat = 10
    case "büyük":
        birim_fiyat = 15
    case _:
        birim_fiyat = 0
        print("Geçersiz boyut")

if birim_fiyat > 0:
    print(f"Birim fiyat: {birim_fiyat} TL")