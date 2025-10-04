# def myFunc(n):
#     return lambda a:a*n

# print(myFunc(6)(8))

sayilar=[1,2,3,4,5,6]
# def karealma(sayi):
#     return sayi **2
# #yazdırırken direkt yazdırmazsın liste yapısına alman lazım
# print(list(map(karealma,sayilar)))

sonuc= list(map(lambda sayi: sayi **2, sayilar))
print(sonuc)

isimler=["ali","ayşe","fatma"]
sonuc= list(map(str.capitalize, isimler))
print(sonuc)
sonuc2=list(filter(lambda x: x[0]=='a',isimler))
print(sonuc2)

