import numpy as np

data= np.array([10,12,13,15,18,25,100,105])
mean= np.mean(data)
standart_sapma= np.std(data)
print(mean)
print(standart_sapma)
z_score= (data-mean)/standart_sapma
print(z_score)
#outliersın z skorarı büyük çıktı burdan da outliersları bulabiliriz