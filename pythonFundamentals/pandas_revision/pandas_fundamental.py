import pandas as pd


data = {
    "EmployeeID": [101, 102, 103],
    "Name": ["Rahul", "Priya", "Arjun"],
    "Salary": [50000, 60000, 70000],
    "Department": ["IT", "HR", "IT"]
}

df = pd.DataFrame(data)
print(df)
# print("The first 2 rows")
# print( df.head(2))
# print("The number of rows and columns", df.shape) #shape tell us the dimention of the dataframe
# print("The column names: ", df.columns)
# print("The data type of each column: ", df.dtypes)
# print(df.info())
# print(df.describe())

# Q1. Easy
# Display employees who belong to the IT department.

df_it = df[df["Department"] == "IT"]
print(df_it)
# Q2. Medium
# Display employees whose salary is greater than 55000 AND whose department is IT.
df_it_high_sal = df[df["Department"] == "IT"]
df_it_high_sal = df_it_high_sal[df_it_high_sal["Salary"] > 55000]
# df_it_high_sal = df[
#     (df["Department"] == "IT") &
#     (df["Salary"] > 55000)
# ]
print(df_it_high_sal)
# Q3. Medium
# Display only the Name and Salary columns for employees earning more than 50000.
df_emp = df[df["Salary"] > 50000 ]
df_emp = df_emp[["Name", "Salary"]]
print(df_emp)

print(df.iloc[1:3, 1:3])

df.iloc[0:2, 0:2]

df = pd.DataFrame({
    "EmployeeID": [101, 102, 103],
    "Name": ["Rahul", "Priya", "Arjun"],
    "Salary": [50000, 60000, 70000]
}, index=[10, 20, 30])
print(df)

print(df.count(df[(df.isna() == True)]))

