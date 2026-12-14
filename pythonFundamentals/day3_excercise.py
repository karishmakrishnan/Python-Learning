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

