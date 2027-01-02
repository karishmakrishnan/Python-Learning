import pandas as pd

df = pd.DataFrame({
    'EmpID': [101, 102, 101, 103, 102],
    'Name': ['A', 'B', 'A', 'C', 'B'],
    'Salary': [30000, 40000, 30000, 50000, 45000]
})
print(df)
result = df.drop_duplicates()
print(result)
# subset	Columns used to identify duplicates
# keep='first'	Keep the first occurrence
# keep='last'	Keep the last occurrence
# keep=False	Remove all occurrences of duplicated records
# inplace=True	Modify the original DataFrame
# ignore_index=True	Reset the resulting index

result = df.drop_duplicates(
    subset=['EmpID'],
    keep='last'
)
print(result)

df = pd.DataFrame({
    'ID': [1, 2, 1, 3, 2],
    'Salary': [10000, 20000, 15000, 30000, 25000]
})
print(df)
duplicate_records = df[
    df.duplicated(subset=['ID'], keep=False)
]
print(duplicate_records)