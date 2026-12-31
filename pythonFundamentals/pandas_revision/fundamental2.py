import pandas as pd

data = {
    "EmployeeID": [101, 102, 103, 104],
    "Name": ["Rahul", "Priya", "Arjun", "Sneha"],
    "Salary": [50000, 70000, 60000, 55000],
    "Department": ["IT", "HR", "IT", "HR"]
}

df = pd.DataFrame(data)
print(df)

sorted_salary = df.sort_values(by=["Department","Salary"], na_position='last',ascending=False)
print(sorted_salary.head())

sorted_df = df.sort_values(by="Salary", inplace=True) #methos return None when we inplace
print(sorted_df) # print None

df.sort_values(by=["Salary", "Department"], inplace=True, ascending=False)
print(df)
