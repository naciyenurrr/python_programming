#12 ye tam bölünebilme(1-100)
# sayılar12=[]
# sayılar12=[sayi for sayi in range(100) if sayi % 12==0]
# print(sayılar12)

# text= "Hello 12345 World"
# sonuc=[i for i in text if i.isdigit()]
# print(sonuc)

# sicakliklar=[20,15,0,-5,-2]
# sonuc2=[i if i>=4 else "buzlanma tehlikesi" for i in sicakliklar]
# print(sonuc2)

# sonuc=[]
# for x in range(3):
#     for y in range(3):
#         sonuc.append((x,y))

sonuc= [(x,y) for x in range(3) for y in range(3) ]
print(sonuc)