from pyspark.sql.functions import *

data = [('Alice', 'HR', 50000),
        ('Bob', 'IT', 70000),
        ('Charlie', 'IT', 65000),
        ('David', 'HR', 55000),
        ('Eva', 'Finance',80000)]
column = ['Employee', 'Department', 'Salary']
df = spark.createDataFrame(data, column)
df.printSchema()
df.show()

avg_df = df.groupBy(col("Department")).agg(avg("Salary")).alias('avg_salary')
avg_df.show()