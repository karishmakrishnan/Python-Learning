# Input (copy into VS Code):
# databases = ["CustomerDB", "SalesDB", "FinanceDB", "HRDB"]

# Requirements:
# 1. Print the second database using positive indexing.
# 2. Print the last database using negative indexing.
# 3. Print the middle two databases using slicing.
# Expected output (set order may vary):
# SalesDB
# HRDB
# ['SalesDB', 'FinanceDB']

databases = ["CustomerDB", "SalesDB", "FinanceDB", "HRDB"]

print(databases[1])
print(databases[-1])
print(databases[1:3])

# 02  Maintain a migration queue
# EASY  |  List methods
# Input (copy into VS Code):
# queue = ["CustomerDB", "SalesDB"]

# Requirements:
# 1. Append "FinanceDB".
# 2. Insert "HRDB" at index 1.
# 3. Remove "SalesDB" by value.
# 4. Print the final queue.
# Expected output (set order may vary):
# ['CustomerDB', 'HRDB', 'FinanceDB']

queue = ["CustomerDB", "SalesDB"]
queue.append("FinanceDB")
queue.insert(1,"HRDB")
queue.remove("SalesDB")
print(queue)
batches = [1500, 500, 2500, 1000]

# Requirements:
# 1. Sort the original list in descending order.
# 2. Print the sorted list.
# 3. Print its length.
# Expected output (set order may vary):
# [2500, 1500, 1000, 500]

batches.sort(reverse=True)
print(batches)
print(len(batches))

# Input (copy into VS Code):
# server = ("AzureSQL", 1433, "Production")

# Requirements:
# 1. Unpack the tuple into server_name, port, environment.
# 2. Print each value on a separate line.
# Expected output (set order may vary):
# AzureSQL
# 1433
# Production

server = ("AzureSQL", 1433, "Production")
server_name, port, environmet = server
print(server_name)
print(port)
print(environmet)

# 05  Remove duplicate IDs
# EASY  |  Sets
# Input (copy into VS Code):
# ids = [101, 102, 101, 103, 102]

# Requirements:
# 1. Convert the list to a set.
# 2. Print the number of unique IDs.
# 3. Check whether 103 is present and print the Boolean.
# Expected output (set order may vary):
# 3
# True
ids = [101, 102, 101, 103, 102]
ids = set(ids)
print("Unique Ids:", len(ids))
print(103 in ids)
# Input (copy into VS Code):
# db = {"name": "SalesDB", "status": "Pending"}

# Requirements:
# 1. Change status to "Completed".
# 2. Add "environment": "Azure".
# 3. Print db["name"] and db["status"].
# Expected output (set order may vary):
# SalesDB
# Completed
db = {"name": "SalesDB", "status": "Pending"}
db["status"] = "Completed"
db["Environment"] = "Azure"

print(db["name"])
print(db["status"])

databases = ["CustomerDB", "SalesDB", "FinanceDB"]

# Requirements:
# 1. Use enumerate starting from 1.
# 2. Print each number followed by the database name.
# Expected output (set order may vary):
# 1 CustomerDB
# 2 SalesDB
# 3 FinanceDB
for index, val in enumerate(databases,start=1):
    print(index, " ", val)
migrations = [["CustomerDB", 10000, 10000], ["SalesDB", 20000, 19500], ["HRDB", 8000, 8000]]

# Requirements:
# 1. Loop over the inner lists.
# 2. Print database name and either "Match" or "Mismatch".
# 3. Count and print how many databases matched.
# Expected output (set order may vary):
# CustomerDB: Match
# SalesDB: Mismatch
# HRDB: Match
# Matched: 2

count = 0
is_match = False
for databases in migrations:
    for db in databases:
        if databases[1] == databases [2]:            
            is_match = True
            db_name  = databases[0]
            break          
        else:
            is_match  = False
            break            
    if is_match:
        print(db_name,":","Match")
        count +=1
    else:
        print(db_name,":","Mismatch")

print("Matched: ", count)

batches = [("B1", 1000), ("B2", 1500), ("B3", 500)]

# Requirements:
# 1. Use tuple unpacking inside a for loop.
# 2. Print each batch name and count.
# 3. Print the total number of records.
# Expected output (set order may vary):
# B1: 1000
# B2: 1500
# B3: 500
# Total: 3000
total = 0
for batch in batches:
    name, count = batch
    print(name,":", count)
    # print("Count: ", count)
    total  += count
print("Total: ", total)

# Input (copy into VS Code):
source = {101, 102, 103, 104}
target = {102, 103, 105}

# Requirements:
# 1. Find IDs common to both sets.
# 2. Find IDs missing from target.
# 3. Find IDs present only in target.
# 4. Find IDs exclusive to either side.
# Expected output (set order may vary):
# Common: {102, 103}
# Missing from target: {101, 104}
# Only in target: {105}
# Different: {101, 104, 105}
