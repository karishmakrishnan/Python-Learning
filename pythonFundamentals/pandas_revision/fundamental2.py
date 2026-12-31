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


# sort by index

import pandas as pd

df = pd.DataFrame(
   data,
    index=[30, 10, 20, 40]
)

print(df)

sort_index_column = df.sort_index(axis=1, ascending=True)
print(sort_index_column)

sort_index_row = df.sort_index(ascending=False)
print(sort_index_row)

df.sort_index(ascending=False,inplace=True)
print(df)

# rename in pandas
df = pd.DataFrame({
    "EmpID": [101, 102, 103],
    "EmpName": ["Rahul", "Priya", "Arjun"],
    "Sal": [50000, 60000, 70000]
})

new_df = df.rename({
    "EmpID" : "EmployeeID",
    "EmpName": "EmployeeName",
    "Sal": "Salary"
}, axis = 1, errors="raise",inplace=False)

new_df = df.rename(columns={
    "EmpID" : "EmployeeID",
    "EmpName": "EmployeeName",
    "Sal": "Salary"
}, errors="raise",inplace=False)

print(new_df)

df = pd.DataFrame({
    "EmpID": [101, 102, 103],
    "EmpName": ["Rahul", "Priya", "Arjun"],
    "Sal": [50000, 60000, 70000]
})

new_df2 = df.rename({0:" first",1: "Second",2: "Third"}, axis=0, errors="raise")
new_df2 = df.rename(index={0:" first",1: "Second",2: "Third"}, errors="raise", inplace=True)
print(new_df2)

# drop

df = pd.DataFrame({
    "EmployeeID": [101, 102, 103, 104],
    "Name": ["Rahul", "Priya", "Arjun", "Sneha"],
    "Salary": [50000, 60000, 70000, 55000],
    "Department": ["IT", "HR", "IT", "Finance"]
}, index = [10,20,30,40])

print(df)

new_df = df.drop(columns=["Department","Salary"])

new_df2 = df.drop(index=[30, 40])
new_df3 = df.drop(labels=["EmployeeID"], axis = 1, inplace=False)
new_df4 = df.drop("Department", axis=1, errors="raise")
print(new_df2)
print(new_df)
print(new_df3)
print(new_df4)

# astype() to conver Series or Column datatype to another



df = pd.DataFrame({
    "EmployeeID": ["101", "102", "103"],
    "Salary": ["50000", "60000", "70000"],
    "Experience": [2, 3, 5]
})

df.info()

new_df = df.astype({
    "EmployeeID" : int,
    "Salary" : float
})

new_df.info()

df["EmployeeID"] = df["EmployeeID"].astype(int, errors='raise')
df["EmployeeID"] = pd.to_numeric(df["EmployeeID"], errors='coerce') # if any value cannot be converted will be None type

# apply() used for applying function or set of rules to df

df = pd.DataFrame({
    "EmployeeID": [101, 102, 103],
    "Salary": [50000, 60000, 70000]
})

def bonus(num):
    return num * 2.5
print(df)
df["bonus_salary"] = df["Salary"].apply(bonus)
print(df)

df["Salary"] = df["Salary"].apply(lambda x: x+1000)
print(df)

df["Salary_status"] = df["Salary"].apply(lambda Salary:"High" if Salary>60000 else "Low")
df["Salary"] = df["Salary"] + 2000
print(df)
df["Experience"] = [1,2,3]
print(df)

def bonus_exp(row):
    if row["Experience"] > 2:
        return row["Salary"] * 2.0
    elif row["Experience"] >= 3:
        return row["Salary"] * 3.0
    else:
        return row["Salary"] * 1.5

df["Experience_bonus"] = df.apply(bonus_exp, axis=1)
print(df)
