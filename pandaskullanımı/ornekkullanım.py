import pandas as pd

# Veri setini yüklüyoruz
df = pd.read_csv("veri_seti.csv")

# Eksik verilerin yerlerini True/False olarak gösterir
missing_value = df.isnull()
print("Eksik değer olan hücreler:\n", missing_value)

# Eksik verili satırları tamamen kaldırmak istersek:
without_missing_value = df.dropna()
print("Eksik veriler kaldırıldıktan sonraki hali:\n", without_missing_value)

# Eksik verileri sabit bir değerle doldurmak (örneğin 130)
df["Calories"] = df["Calories"].fillna(130)

# "Date" sütunundaki string verideki hatalı karakterleri temizle
df["Date"] = df["Date"].str.replace("'", "", regex=True)

# Eksik tarihleri belirli bir string veri ile doldur
df["Date"] = df["Date"].fillna("2020/12/22")

# Date sütununu datetime formatına dönüştür
df["Date"] = pd.to_datetime(df["Date"], format="%Y/%m/%d", errors="coerce")

# Calories sütunundaki eksik verileri ortalama değerle doldur
x = df["Calories"].mean()
df["Calories"].fillna(x, inplace=True)

# Duration sütununda yanlış girilmiş değeri düzelt
# 450 yerine 45 olmalıymış çünkü normalde 30-60 arasında olmalı
df.loc[7, "Duration"] = 45

# Yanlış formatlı tarihi düzelt
df['Date'] = pd.to_datetime(df['Date'])  # Formatı düzelt
df.loc[26, 'Date'] = '2020-12-26'        # Hatalı tarihi düzelt

# Duplicate (kopya) satırları kontrol et
print("Duplicate satırlar:\n", df.duplicated())

# Duplicate (kopya) satırları kaldır
df.drop_duplicates(inplace=True)

# İlk 5 satır (default)
print("İlk 5 satır:\n", df.head())

# Son 5 satır (default)
print("Son 5 satır:\n", df.tail())

# İstatistiksel özet
print("İstatistiksel özet:\n", df.describe())


