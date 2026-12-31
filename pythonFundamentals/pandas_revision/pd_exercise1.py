import pandas as pd

df = pd.DataFrame({
    "EmpID": ["101", "102", "103", "104", "105"],
    "EmpName": ["Rahul", "Priya", "Arjun", "Sneha", "Amit"],
    "Salary": ["50000", "70000", "ABC", "60000", "80000"],
    "Experience": [2, 6, 4, 8, 3],
    "Department": ["IT", "HR", "IT", "Finance", "HR"]
})

# Rename EmpID to EmployeeID and EmpName to EmployeeName.
# Convert EmployeeID into integer.
# Convert Salary into numeric, replacing invalid values with NaN.
# Remove rows where Salary is missing.
# Create a Bonus column:
# Experience >= 5 → 20% of Salary
# Experience < 5 → 10% of Salary
# Sort the final DataFrame by Bonus in descending order.
# Reset the index so it starts from 0.
def Bonus(row):
    if row["Experience"] >= 5:
        return row["Salary"] * 0.2
    if row["Experience"] < 5:
        return row["Salary"] * 0.1


# Rename EmpID to EmployeeID and EmpName to EmployeeName.
df.rename({
    "EmpID" : "EmployeeID",
    "EmpName": "EmployeeName"
}, inplace=True, axis=1)

# Convert EmployeeID into integer.
df["EmployeeID"] = df["EmployeeID"].astype(int)
# Convert Salary into numeric, replacing invalid values with NaN.
df["Salary"] = pd.to_numeric(df["Salary"], errors='coerce')
# Remove rows where Salary is missing.
missing_salary = df["Salary"].notna()
# df["Salary"] = df["Salary"].dropna(how="any", axis=0)
df = df[missing_salary]
# Create a Bonus column:
df["Salary_Bonus"] = df.apply(Bonus, axis= 1)
# Sort the final DataFrame by Bonus in descending order. and index resetting
df.sort_values(by="Salary_Bonus", ascending= False, inplace=True)
df.reset_index(inplace=True, drop = True)

print(df)

