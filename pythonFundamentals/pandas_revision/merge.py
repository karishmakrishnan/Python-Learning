import pandas as pd

employees = pd.DataFrame({
    'EmpID': [1, 2, 3, 4],
    'Name': ['A', 'B', 'C', 'D'],
    'DeptID': [101, 102, 101, 103]
})

departments = pd.DataFrame({
    'DeptID': [101, 102, 104],
    'Department': ['IT', 'HR', 'Finance']
})

inner = pd.merge(employees, departments, on='DeptID', how='inner')
print(inner)
left = pd.merge(employees, departments, on='DeptID', how='left')
print(left)
right = pd.merge(employees, departments, on='DeptID', how='right')
print(right)
outter = pd.merge(employees, departments, on='DeptID', how='outer')
print(outter)

inner_join = employees.join(departments.set_index('DeptID'), how='inner', on='DeptID')
print(inner_join)

# when both table column names are different
departments.rename(
    {"DeptID": "DepartmentID"}, axis=1, inplace=True
)
print(departments)

left_dept = pd.merge(employees, departments, left_on='DeptID', right_on='DepartmentID', how='inner')
print(left_dept)
left_dept = left_dept.drop(columns=['DeptID'])
print(left_dept)

employees = pd.DataFrame({
    'EmpID': [1, 2],
    'DeptID': [101, 102],
    'Location': ['Bangalore', 'Chennai']
})

departments = pd.DataFrame({
    'DeptID': [101, 102],
    'Location': ['Hyderabad', 'Mumbai']
})

result = pd.merge(
    employees,
    departments,
    on='DeptID',
    suffixes=('_Employee', '_Department')
)
print(result)
result = pd.merge(
    employees,
    departments,
    on='DeptID',
    how='outer',
    indicator=True
)
print(result)

result = pd.merge(
    employees,
    departments,
    on='DeptID',
    how='left',
    validate='one_to_many'
)
print(result)