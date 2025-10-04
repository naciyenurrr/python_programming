import pandas as pd

df = pd.read_csv("apply_function_data.csv")

def performancescore(experience):
    if experience > 10:
        return 1
    else:
        return 0

df["Experience"].apply(performancescore)

df["new_performance"]=df["Experience"].apply(performancescore)
print(df)