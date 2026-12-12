# Tasks
# 1. Create variables for employee name Karishma, ID 1001, department Data Engineering, salary 85000.75, active True, and manager ID None.
# 2. Print each value and its type.
# 3. Change department to Cloud Engineering and print it.
# Your file: day1_q1.py   |   Status: [ ] Not started  [ ] Done  [ ] Reviewed

emp_name = 'Karishma'
emp_id = 1001
department = 'Data Engineering'
salary = 85000.75
is_active = True
mangr_id = None

# A CSV import provides all values as text.
# Given data / starter
# employee_id = "1001"
# salary = "85000.75"
# experience = "4.9"
# is_active = "True"

# Tasks
# 1. Convert ID to int, salary and experience to float, and is_active to a Boolean by interpreting the text correctly.
# 2. Print values and types.
# 3. Explain why bool("False") returns True. by default bool will return True for all string and if it is 0 then false
# Your file: day1_q2.py   |   Status: [ ] Not started  [ ] Done  [ ] Reviewed
employee_id = "1001"
salary = "85000.75"
experience = "4.9"
is_active = "True"

# type() - data type
# int(), float(), bool(), NoneType()

employee_id = int(employee_id)
salary = float(salary)
experience = float(experience)
is_active = bool(is_active)

print("employee id: ", employee_id, end='')
print("emp type: ", type(employee_id))
print("salary: ",salary)
print("salary type: ", type(salary))
print("experience: ",experience)
print("experience type: ", type(experience))
print("is_active: ",is_active)
print("is_activetype: ", type(is_active))

# 3. Explain why bool("False") returns True. by default bool will return True for all string and if it is 0 then false

# Given data / starter
# primary_server = "SQLSERVER01"
# secondary_server = "SQLSERVER02"

# Tasks
# 1. Print original values.
# 2. Swap with one statement and print the new values.
# 3. Explain why this does not perform an actual SQL failover.
# Your file: day1_q3.py   |   Status: [ ] Not started  [ ] Done  [ ] Reviewed

primary_server = "SQLSERVER01"
secondary_server = "SQLSERVER02"

print(primary_server, secondary_server)
primary_server, secondary_server  = secondary_server, primary_server
print(primary_server, secondary_server)

# 3. Explain why this does not perform an actual SQL failover. - this is variable swaping not actual failover
# Given data / starter
# a = 10
# b = 10.0
# c = "10"
# print(a == b)
# print(a == c)
# print(type(a))
# print(type(b))
# print(int(c) == a)

# Tasks
# 1. Write the output of each print statement.
# 2. Explain value equality versus type equality.
# Your file: day1_q4.py   |   Status: [ ] Not started  [ ] Done  [ ] Reviewed

a = 10
b = 10.0
c = "10"
print(a == b) #true
print(a == c) #false
print(type(a)) #int
print(type(b)) #float
print(int(c) == a) #true

# Given data / starter
# total_databases = 125
# databases_per_batch = 10
# migrated_databases = 45

# Tasks
# 1. Find complete batches using // and leftover databases using %.
# 2. Find total batches including a partial batch.
# 3. Increase migrated_databases by 20 using +=.
# 4. Calculate pending databases.
# 1 & 2 are confusing

total_databases = 125
databases_per_batch = 10
migrated_databases = 45
complete_batch_count = total_databases // databases_per_batch
leftover_database = total_databases % databases_per_batch
migrated_databases +=20
pending_database = total_databases - migrated_databases

print(complete_batch_count)
print(leftover_database)
print(migrated_databases)
print(pending_database)

cpu_usage = 92
memory_usage = 75
data_io_usage = 88
database_online = True
active_blocking = False

# Tasks
# 1. Check CPU > 80.
# 2. Check CPU > 80 and Data IO > 80.
# 3. Check CPU > 90 or memory > 90.
# 4. Check online and no active blocking.
# 5. Check CPU is between 70 and 95 inclusive.

print(cpu_usage > 80)
print(cpu_usage >80 and data_io_usage > 80)
print(cpu_usage > 90 or memory_usage > 90)
print(database_online == True and active_blocking == False)
print(cpu_usage >=70 and cpu_usage <=95)


approved_databases = ["CustomerDB", "FinanceDB", "SalesDB", "HRDB"]
server_name = "AzureSQLServer01"

# Tasks
# 1. Check FinanceDB is approved.
# 2. Check InventoryDB is not approved.
# 3. Check Azure is in server_name.
# 4. Perform a case-insensitive check for azure.
# 5. Check HRDB is approved.

print("Finance Db is approved:", "FinanceDB" in approved_databases)
print("Inventory DB is not approved:", "Inventory" not in approved_databases )
print("Azure is in server name:", "Azure" in server_name)
print("HRDB is approved:", "HRDB" in approved_databases)

source_records = [101, 102, 103]
target_records = [101, 102, 103]
backup_records = source_records
manager_id = None

# Tasks
# 1. Check equality of source and target contents.
# 2. Check whether source and target are the same object.
# 3. Check whether backup and source are the same object.
# 4. Check manager_id is None.
# 5. Explain == versus is.

print(source_records == target_records)
print(source_records is target_records)
print(backup_records is source_records)
print(manager_id == None)
# == checkes the values and is checks the object, so even if the values are equal but objects are different then is will return false

a = 10
b = 20
c = 30
print(a < b and b < c) # true
print(a > b or c > b) # true
print(not (a == 10)) #false
print(10 in [10, 20, 30]) #true
print("10" in [10, 20, 30]) #false

# Tasks
# 1. Predict each output.
# 2. Run and compare; explain any incorrect prediction.
