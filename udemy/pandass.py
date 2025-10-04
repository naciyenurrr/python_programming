import numpy as np
import pandas as pd

#series ler tek bir stün tutarlar one dimension ama dataframe iki boyutludur
data= np.random.randn(4,3)
print(data)
data_frame = pd.DataFrame(data)
print(data_frame)
print(type(data_frame[0]))

data = {
    "İsim": ["Ali", "Ayşe", "Mehmet"],
    "Yaş": [25, 30, 22],
    "Şehir": ["İstanbul", "Ankara", "İzmir"]
}

df = pd.DataFrame(data)
print(df)
print(df.iloc[1])