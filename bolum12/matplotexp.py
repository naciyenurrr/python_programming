import numpy as np
import matplotlib.pyplot as plt

data1= np.linspace(0,10,20)
data2= data1 **2
my_fig, my_axes= plt.subplots()
my_axes.plot(data1,data2,color="#596AC2",alpha=0.4,linestyle="--")#alpha=transparanlık ölçüsü
my_axes.plot(data2,data1,color="#8F3988",alpha=0.9)
plt.show()
plt.scatter(data1,data2)
plt.show()
new_arr=np.random.randint(0,100,50)
plt.hist(new_arr)
plt.show()
plt.boxplot(new_arr)
plt.show()
