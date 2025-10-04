import pandas as pd

salary= {"ali": 17000, "ayşe": 20000, "veli": 25000}

salary_table = pd.Series(salary)

print(salary_table)

data = {
  "name": ["ali", "ayşe", "veli"],
  "salary": [50000, 40000, 45000]
}

salary_table= pd.DataFrame(data)

print(salary_table)

salary_table= pd.DataFrame(data, index=["1.Çalışan", "2.Çalışan","3.Çalışan"])