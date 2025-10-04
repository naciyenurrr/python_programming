import csv

# with open("arabalar.csv","w",newline='') as file:
#     csv_writer = csv.writer(file)
#     csv_writer.writerow(["Marka","Model"])
#     csv_writer.writerow(["Toyota","Corolla"])
#     csv_writer.writerow(["Mazda", "CX-5"])

# bilgi ekleme 
# with open("arabalar.csv", "a") as file:
#     csv_writer = csv.writer(file)
#     csv_writer.writerow(["Mazda","silva"])

# with open("urunler.csv") as file:
#     csv_reader= csv.reader(file)
#     with open("yeni_urunler", "w",newline='') as file2:
#         csv_writer= csv.writer(file2)
#         for urun in csv_reader:
#             csv_writer.writerow(u.upper() for u in urun)

# değerler üzerinde r+ hem yazma hem okuma mantığı ile değişiklik yapabiliriz

with open("urunler.csv", "r+",newline='') as file:
    csv_reader= csv.reader(file)
    csv_writer= csv.writer(file)
    
    next(csv_reader)

    urunler= [[u[0],u[1],float(u[2]) * 1.2,u[3],u[4],u[5]] for u in csv_reader]

    file.seek(0)
    csv_writer.writerow(["Id","ProductName","Price","IsActive","Category","Rating"])
    csv_writer.writerows(urunler)