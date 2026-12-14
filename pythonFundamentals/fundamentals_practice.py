a = 10 + 20 # int 
b = 9.667 # float
word = "hjhkhjgu" #str
True & False

is_active = True #bool

val = None

#type() == print datatype

print(type(a))
print(type(b))
print(type(word))
print(type(is_active))
print(type(val))

employee_id = "1001" 
print(type(employee_id))
salary = "85000.75" 

experience = "4.7" 

is_active = 1# --True  

employee_id = int(employee_id)
print(type(employee_id))
experience = float(experience)
print(experience)
is_active = bool(is_active)
print("is_active: ", is_active)
# experience = float(experience)

a,b,c = 10, 20, 300

val1 = 20
val2 = 40

# temp = 0

# temp = val1
# val1 = val2
# val2 = temp

val1, val2 = val2, val1

a+b 
a-b
a*b
print(c/b)
print(c//b)
print(c%b)
primary_server = "SQLSERVER01" 


print("-----------------")
cpu, io = 92, 88 

database_online = True 

blocking = False 

print(cpu > 80 and io > 80)                  # True 

print(cpu > 90 or io > 90)                   # True 

print(not blocking)      # True 

b = 0 

print(b != 0 and 10 / b > 2)  # false and false-->false false and true ---> false true and tue --> true
# false or ture --> true  false or false --> false  true or true --> true

source_records = 150000 

target_records = 149500 

print(source_records == target_records)  # False 

print(source_records != target_records)  # True 

print(70 <= 85 <= 90)                 # True 

print(100 == "100")                 # False 


# membership 
approved = ["CustomerDB", "FinanceDB", "SalesDB"] 

print("FinanceDB" in approved)               # True 

print("CustomerDB" not in approved)                # True 

server = "AzureSQLServer01" # -->azuresqlserver01

print("azure" in server.lower())             # True 

record = {"database": "FinanceDB", "status": "Completed"} 

print("status" in record)                   # True 

print("Completed" in record.values())       # True 





source = [101, 102, 103] #  xh28786  <----backup

target = [101, 102, 103] # hx24445

backup = source 

print(source == target)  # True 

print(source is target)  # False 

print(source is backup)  # True 

manager_id = None 

print(manager_id is None)  # True 


# assigment operators
migrated = 50 # migrated = migrated + 10 --> 60  ---> migrated += 10

migrated += 20  # 70 

pending = 100 

pending -= 20   # 80# pending = pending - 20

# Use !=, >, <, >=, <= for other comparisons. 

source_records = 150000 

target_records = 149500 

print(source_records == target_records)  # False 

print(source_records != target_records)  # True 

print(70 <= 85 <= 90)                 # True 

print(100 == "100")  
