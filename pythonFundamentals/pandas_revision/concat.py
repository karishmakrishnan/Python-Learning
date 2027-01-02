import pandas as pd

df1 = pd.DataFrame({
    'EmpID': [1, 2],
    'Name': ['A', 'B']
})

df2 = pd.DataFrame({
    'EmpID': [3, 4],
    'Name': ['C', 'D'],
    'exp':[2,3]
})

result = pd.concat([df1, df2])
result1 = pd.concat([df1, df2], axis=1)
result2 = pd.concat([df1,df2], join='inner')
result3 = pd.concat([df1,df2], join='outer', ignore_index=True)
print(result3)

df1 = pd.DataFrame({
    'ID': [1, 2, 3],
    'Name': ['A', 'B', 'C']
}, index=[0, 1, 2])

df2 = pd.DataFrame({
    'Salary': [10000, 20000, 30000]
}, index=[1, 2, 3])

result = pd.concat(
    [df1, df2],
    axis=1,
    join='inner'
)
result = pd.concat(
    [df1, df2],
    axis=1,
    join='outer'
)
print(result)

df1 = pd.DataFrame({
    'ID': [1, 2],
    'Name': ['A', 'B']
})

df2 = pd.DataFrame({
    'ID': [3, 4],
    'Salary': [30000, 40000]
})

result = pd.concat(
    [df1, df2],
    ignore_index=True,
    join='outer'
)
print(result)

# axis=0: Stack rows, matching column names.
# axis=1: Add columns, matching row indexes.
# join='outer': Keep all labels on the other axis.
# join='inner': Keep only common labels on the other axis.
# ignore_index=True: Reset labels on the concatenation axis