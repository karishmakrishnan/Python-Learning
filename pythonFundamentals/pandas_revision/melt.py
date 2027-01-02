import pandas as pd

df = pd.DataFrame({
    'EmpID': [101, 102],
    'Jan': [10000, 12000],
    'Feb': [15000, 18000],
    'Mar': [20000, 25000]
})

result = pd.melt(
    df,
    id_vars=['EmpID'],
    value_vars=['Jan', 'Feb', 'Mar'],
    var_name='Month',
    value_name='Sales'
)

print(result)