import pandas as pd

data = {
    'Employee': ['A', 'B', 'C', 'D', 'E', 'F'],
    'Department': ['IT', 'HR', 'IT', 'HR', 'IT', 'Finance'],
    'Salary': [50000, 40000, 60000, 45000, 70000, 55000]
}
data["Location"] = ["Bangalore", "Chennai", "Bangalore", "Chennai", "Chennai", "Pune"]
df = pd.DataFrame(data)

print(df)

df_sum_transform = df.groupby('Department')['Salary'].transform('sum')
print(df_sum_transform)

df["Dept_sum"] = df.groupby('Department')['Salary'].transform('sum')
print(df_sum_transform)
print(df)
df["cum_sum"] = df.groupby('Department')['Salary'].transform('cumsum')
print(df)

# filter in groupby

result  =  df.groupby('Department', as_index=False).filter(
                                lambda group: group['Salary'].mean() > 50000
)

print(result)
dept_count = df.groupby('Department').filter( lambda group: len(group) > 2)
print(dept_count.reset_index(drop=True))