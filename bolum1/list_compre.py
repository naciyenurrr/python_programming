# #yeni_liste = [ifade for eleman in iterasyon if koşul]

# cift_sayılar= [i for i in range(100) if i %2==0]
# print(cift_sayılar)

# çarpım_tablosu = [x * y for x in range(1, 4) for y in range(1, 4)]
# print(çarpım_tablosu)  # Çıktı: [1, 2, 3, 2, 4, 6, 3, 6, 9]

# kelime = "python"
# büyük_harfler = [harf.upper() for harf in kelime]
# print(büyük_harfler)  # Çıktı: ['P', 'Y', 'T', 'H', 'O', 'N']

# sonuclar = ["Çift" if i % 2 == 0 else "Tek" for i in range(5)]
# print(sonuclar)  # Çıktı: ['Çift', 'Tek', 'Çift', 'Tek', 'Çift']

urun_fiyatlari=[3000,2000,2345,7654,2300]
vergiler=[]
vergiler=[fiyat*1.18 for fiyat in urun_fiyatlari if fiyat >2000]
print(vergiler)