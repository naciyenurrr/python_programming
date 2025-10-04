import os
import pandas as pd

excel_dosyasi = "isten_cikanlar.xlsx"       
id_sutun_adi = "ID"                          
resim_klasoru = "tum_calisanlar_fotolar"    

df = pd.read_excel(excel_dosyasi)

# ID'leri listeye çevirme 
isten_cikan_idler = df[id_sutun_adi].astype(str).tolist()

for dosya_adi in os.listdir(resim_klasoru):
    dosya_yolu = os.path.join(resim_klasoru, dosya_adi)

    if os.path.isfile(dosya_yolu) and dosya_adi.split('.')[0] in isten_cikan_idler:
        try:
            os.remove(dosya_yolu)
            print(f"Silindi: {dosya_adi}")
        except Exception as e:
            print(f"HATA ({dosya_adi}): {e}")

print("Silme işlemi tamamlandı.")