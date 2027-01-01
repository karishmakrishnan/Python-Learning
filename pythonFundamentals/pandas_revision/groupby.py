import pandas as pd

data = {
    'Employee': ['A', 'B', 'C', 'D', 'E', 'F'],
    'Department': ['IT', 'HR', 'IT', 'HR', 'IT', 'Finance'],
    'Salary': [50000, 40000, 60000, 45000, 70000, 55000]
}
data["Location"] = ["Bangalore", "Chennai", "Bangalore", "Chennai", "Chennai", "Pune"]
df = pd.DataFrame(data)

print(df)

print(df.groupby('Department'))

df_dep_salary = df.groupby(by='Department', sort=False, as_index=False)['Salary'].sum() #sum of salary
df_dep_salary_avg = df.groupby(by='Department')['Salary'].mean()# avg of salary in each gp
df_dep_salary_max = df.groupby(by='Department')['Salary'].max() # Max Salary in each dep
df_dep_salary_min =  df.groupby(by='Department')['Salary'].min()

# print(df_dep_salary)
# print(df_dep_salary_avg)
# print(df_dep_salary_max)
# print(df_dep_salary_min)

# using agg for multiple aggrigate

df_dept_salary_agg = df.groupby(by='Department').agg(
                                Avg_Salry = ("Salary", "mean"),
                                Sum_Salary = ("Salary", "sum"),
                                Max_Salary = ("Salary", "max"),
                                Min_Salary = ("Salary", "min"),
                                Dept_Count = ("Employee", "count")
)

print(df_dept_salary_agg)

# group by multiple columns

df_salary_location_agg = df.groupby(['Department', 'Location']).agg(
                                                      Avg_Salry = ("Salary", "mean"),
                                                      Sum_Salary = ("Salary", "sum"),
                                                      Max_Salary = ("Salary", "max"),
                                                      Min_Salary = ("Salary", "min"),
                                                      Emp_Count = ("Employee", "count")      
)
print(df_salary_location_agg)