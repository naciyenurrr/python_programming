import csv

#online yemek siparişi veren kişi sayısı
with open("onlinefoods.csv","r") as file:
    csv_reader= csv.reader(file)
    liste= list(csv_reader)
    print(len(liste)-1) # -1 yapmamzın sebebi başlık satırını çıkarmak

with open("onlinefoods.csv",newline='') as file2:
    csv_reader2= csv.DictReader(file2)
    totalogrenci=0
    for i in csv_reader2:
        if i["Occupation"]=="Student":
            totalogrenci +=1
    print(f"Toplam öğrenci sayısı: {totalogrenci} ")


with open("onlinefoods.csv",newline='') as file3:
    csv_reader3= csv.DictReader(file3)
    total20_30=0
    for x in csv_reader3:
        if int(x["Age"]) >20 and int(x["Age"]) < 30:
            print(x["latitude"], x["longitude"])
            total20_30 +=1
    print(f"20 ile 30 yaşının arasında kişi sayısı: {total20_30}")
        