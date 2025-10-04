import pandas as pd 
import numpy as np

df= pd.read_csv("employee.csv")
df_grouped=df.groupby("City")
#print(df_grouped.describe())
print(df_grouped["Salary"].mean())