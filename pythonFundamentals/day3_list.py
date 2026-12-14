
 #             -4  |   -3  |    -2       | -1
list_demo = ["db",36, "on-prem", 1269.8786]
            #  0 | 1 |  2     | 3 

list2 = ["apple", "banana", "orange"]
list3 = [1,2,3,4,5]
print(list_demo[0])

a = list2[1]
print(a)
# list2[start:stop:step]

print(list_demo[0:2:1])
records = [100, 200, 300, 400, 500, 600]
print(records[1:4])
print(records[:5])
print(records[2:])
print(records[::2])

databases = [
    "CustomerDB",
    "SalesDB",
    "FinanceDB",
    "HRDB",
    "ReportDB"
]
# Write Python code to print the third database using positive indexing.
print(databases[2])
# Write Python code to print the last database using negative indexing.
print(databases[-1])
print(databases[1:4])
# reverse the list
print(databases[::-1])
databases = ["CustomerDB", "SalesDB"]
# Add "FinanceDB" using append().
# Add "HRDB" and "ReportDB" using extend().
# Print the final list.
databases.append("FinanceDB")
databases.extend(['HRDB', 'ReportDB'])
print(databases)

batches = [1000, 2000, 0, 1500, 2500]
batches.remove(0)
batches.sort(reverse= True)
print(batches)
for index, db in enumerate(databases):
    print(index, db)
print("----------------------------------------------")
for index, db in enumerate(databases, start=1):
    print(index, db)
# nested list
databases = [
    ["CustomerDB", 10000],
    ["SalesDB", 20000],
    ["FinanceDB", 15000]
]
print(databases[0][0])
for db_name, record_count in databases:
    print(db_name, record_count)
for db in databases:
    print("Database:", db[0])
    print("Records:", db[1])
records = [
    [100, 200],
    [300, 400],
    [500, 600]
]

for row in records:
    for value in row:
        print(value)

databases = ["CustomerDB", "SalesDB", "FinanceDB"]
for index, db in enumerate(databases, start=1):
    print(index, db)
migration = [
    ["CustomerDB", 10000, 10000],
    ["SalesDB", 20000, 19500],
    ["FinanceDB", 15000, 15000]
]

# Use a for loop to process each database.
# Compare its source and target counts.
# Print "Success" when counts match.
# Print "Mismatch" when counts differ.

for db in migration:
    print("Database:", db[0])
    if db[1] == db [2]:
        print("Matches")
        print("Success")
    else:
        print("Doesn't match")
batches = [
    [100, 200],
    [300, 400],
    [500, 600]
]
# Use nested for loops.
# Print every number individually.
# Calculate the total of all numbers.
# Print the final total.

for row in batches:
    for num in row:
        print(num)