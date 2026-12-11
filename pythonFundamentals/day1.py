emp_name = 'Karishma' # string (str)
print(emp_name) 
emp_id   = 1001 # int
print(emp_id)
department = 'Database Administration' # str/string
print(department)
salary = 75000
print(salary)
salary    = salary+10000.989 # float and implecit conversion
print(salary)
# camel - emplyName
# pascal - EmplyName - class
# snake - emply_name - variables and function
# print(emp_name)
# print(emp_id)
# print(department)
# print(salary)
# data types = int, float, str, bool and NoneType
source_server, target_server, database_name, migration_status = "OnPremSQL01", "AzureSQL01", "CustomerDB", "Pending"
print("------------------")
print(source_server, target_server)
print(target_server)
print(database_name)
print(migration_status)

#swaping

# traditional swaping
a = 10
b = 20

temp = 0

temp  = a
a = b 
b = temp

print("a= ",a) 
print("b= ", b)
# python swaping using muli assigment

c = 100
d = 200

c,d = d, c

print ( c, d)


emp_id = '100'
print(type(emp_id))

emp_id = int(emp_id)
print(type(emp_id))


# int(), float(), str() , bool()

salary = float(salary)

is_active = "falseruesss"
print(bool(is_active))

is_active = True
print(is_active)
is_active = False
print(is_active)


bool_val = -10
print(bool(bool_val))

emp_id = '1278srp'
# print(int(emp_id))

ad  = 123.798654

print(str(ad))

# Arithmetic operator
# +-*  // % **

a = 34

b = 72

print(a+b, a-b, a*b)

print(a//b, a%b, a**2)

approved = ["CustomerDB", "FinanceDB", "SalesDB"]
print("FinanceDB" in approved)               # True
print("HRDB" not in approved)                # True
server = "AzureSQLServer01"
print("azure" in server.lower())             # True
record = {"database": "FinanceDB", "status": "Completed"}
print("status" in record)                   # True
print("Completed" in record.values())       # True

source = [101, 102, 103]
target = [101, 102, 103]
backup = source
print(source == target)  # True
print(source is target)  # False
print(source is backup)  # True
manager_id = None
print(manager_id is None)  # True



name = input() #always take string 
print(name)