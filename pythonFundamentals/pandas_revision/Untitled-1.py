import pandas as pd


data = {
    "EmployeeID": [101, 102, 103],
    "Name": ["Rahul", "Priya", "Arjun"],
    "Salary": [50000, 60000, 70000],
    "Department": ["IT", "HR", "IT"]
}

df = pd.DataFrame(data)

print(df)