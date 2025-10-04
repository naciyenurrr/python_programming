import pandas as pd

# dosyaları okuma
train = pd.read_csv("train.csv")
test = pd.read_csv("test.csv")

from sklearn.linear_model import LinearRegression
model = LinearRegression()

X_train = train.drop('SalePrice', axis=1)
y_train = train.loc[:,'SalePrice']
#tahmin edilmek istenen hedef değer
model.fit(X_train,y_train)
# x_traindeki özellikler y_traindeki hedef değer arasında ilişki kurar
X_test = test.drop('SalePrice', axis=1)
y_test = test.loc[:,'SalePrice']

predictions = model.predict(X_test)

from sklearn.metrics import mean_squared_error
from numpy import sqrt

rmse = sqrt(mean_squared_error(y_test, predictions))
print(rmse)

comparison = pd.DataFrame({"Actual Values": y_test,"Predictions": predictions})
print()