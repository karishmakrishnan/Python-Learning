import pandas as pd

df = pd.DataFrame({
    'Department': ['IT', 'IT', 'HR', 'HR'],
    'Month': ['Jan', 'Feb', 'Jan', 'Feb'],
    'Sales': [10000, 15000, 8000, 12000]
})

# print(df)

df_pivot = df.pivot(index='Department', columns='Month', values='Sales')
# print(df_pivot)

# Parameter	Purpose
# index	Column whose values become row labels
# columns	Column whose values become new column labels
# values	Column containing the values to populate the table

# pivot table
# Parameter	Purpose
# index	Grouping column for rows
# columns	Grouping column for columns
# values	Values to aggregate
# aggfunc	Aggregation function, default is mean
# fill_value	Replace missing result cells
# margins=True	Add totals
# dropna	Control exclusion of certain missing-value groups/columns
pivotr_table = df.pivot_table(
    index='Department',
    columns='Month',
    values='Sales',
    aggfunc='sum'
)

print(pivotr_table)

df = pd.DataFrame({
    'Department': ['IT', 'IT', 'HR', 'HR', 'IT'],
    'Month': ['Jan', 'Jan', 'Jan', 'Feb', 'Feb'],
    'Sales': [10000, 20000, 15000, 12000, 30000]
})

result = df.pivot_table(
    index='Department',
    columns='Month',
    values='Sales',
    aggfunc='sum',
    fill_value=0
)
print(result)
result = df.pivot_table(
    index='Department',
    columns='Month',
    values='Sales',
    aggfunc='sum',
    fill_value=0,
    margins=True
)

print("--------------------")
print(result)

print("---------------------")
result = df.pivot_table(
    index='Department',
    columns='Month',
    values='Sales',
    aggfunc=['sum','mean', 'min','max'],
    fill_value=0,
    # margins=True
)
print(result)
print("--------------------------------")
df = pd.DataFrame({
    'Department': ['IT', 'IT', 'HR', 'HR', 'IT', 'HR'],
    'Month': ['Jan', 'Jan', 'Jan', 'Feb', 'Feb', 'Feb'],
    'Sales': [10000, 20000, 15000, 12000, 30000, 18000]
})
print(df)
print("+++++++++++++++++++++++++++")
result = df.pivot_table(
    index='Department',
    columns='Month',
    values='Sales',
    aggfunc='mean',
    margins=True
)
print(result)

df = pd.DataFrame({
    'Department': ['IT', 'IT', 'HR', 'HR'],
    'Month': ['Jan', 'Feb', 'Jan', 'Feb'],
    'Sales': [10000, 20000, 15000, 12000],
    'Quantity': [5, 10, 3, 6]
})

result = df.pivot_table(
    index='Department',
    columns='Month',
    values=['Sales', 'Quantity'],
    aggfunc='sum'
)
print(result)

result = df.pivot_table(
    index='Department',
    columns='Month',
    values=['Sales', 'Quantity'],
    aggfunc={
        'Sales': 'sum',
        'Quantity': 'mean'
    }
)
print(result)