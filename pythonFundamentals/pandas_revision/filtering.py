import pandas as pd
import numpy as np

data = {
    "EmployeeID": [101, 102, 103, 104],
    "Name": ["Rahul", "Priya", None, "Sneha"],
    "Salary": [50000, None, 70000, 60000],
    "Department": ["IT", "HR", "IT", None]
}

df = pd.DataFrame(data)
missing = df.isna()
missing_count = missing.sum()
print(df)
print(missing)
print(missing_count)
df["Missing_Salary"] = df["Salary"].isna() #adding new column in existing df
print(df)
# Requirement: Display only employees whose Salary is missing.
missing_salary = df["Salary"].isna()

new_df = df[missing_salary]
print(new_df)

data = {
    "EmployeeID": [101, 102, 103, 104],
    "Name": ["Rahul", "Priya", None, "Sneha"],
    "Salary": [50000, None, 70000, 60000],
    "Department": ["IT", "HR", "IT", None]
}

df = pd.DataFrame(data)
print(df)
# Q1. Replace missing values in the Department column with "Unknown".
df["Department"] = df["Department"].replace(np.nan, "Unknown")
# Q2. Replace missing values in the Name column with "Not Provided".
df["Name"] = df["Name"].replace(np.nan, "Not Provided")
df["Department"] = df["Department"].fillna("Unknown")
df["Name"] = df["Name"].fillna("Not Provided")
# Q3. Create a new DataFrame containing only
#  employees whose Salary is not missing.
filltered_emp = pd.DataFrame()
missing_salary = df["Salary"].isna()
missing_salary = df["Salary"].notna()
filltered_emp = df[~missing_salary]
print(df)
print(filltered_emp)


# Three Important dropna() Variations
# remove row containing any missing value
df.dropna()

# remove row only when every value is missingdf.dropna(how="all")
df.dropna(how="all")

# remove rows only when specific value from a column is missing

df.dropna(subset=["Salary"])

import pandas as pd

df = pd.DataFrame({
    "ID": [101, 102, 103, 104, 105],
    "Name": ["Rahul", None, "Arjun", None, "Sneha"],
    "Salary": [50000, 60000, None, None, 75000],
    "Department": ["IT", "HR", None, None, "Finance"]
})

# Q1. Remove rows where both Name and Salary are missing.
print(df)
df.dropna(subset=["Name","Salary"], inplace=True)
print(df)
# df.dropna(subset=["Salary"], inplace=True)
# print(df)

# Q2. Remove rows where either Name or Salary is missing.
condition  = df["Name"].isna() | df["Salary"].isna()
df[condition] = df.dropna(subset=["Name","Salary"], inplace=True)
# Q3. Remove columns where every value is missing.
df.dropna(inplace=True)