def asal_mi(n):
    if n <= 1:                # 1 veya daha küçük sayılar asal değildir
        return False
    for i in range(2, int(n**0.5) + 1):   # 2'den başlayıp kareköküne kadar kontrol et
        if n % i == 0:        # Eğer tam bölünürse asal değildir
            return False
    return True               # Hiçbir bölen bulunmadıysa asal sayıdır

# Kullanıcıdan sayı al
sayi = int(input("Bir sayı giriniz: "))

# Kontrol et ve yazdır
if asal_mi(sayi):
    print(f"{sayi} bir asal sayıdır.")
else:
    print(f"{sayi} asal sayı değildir.")
