sayilar=[1,34,56,2,34]
sayilar.sort()
print(sayilar)

kurslar = [
    {"title": "python", "count": 100},
    {"title": "java", "count": 200},
    {"title": "c++", "count": 120}
]


sonuc = sorted(kurslar, key=lambda kurs: kurs["count"])

print(sonuc)











