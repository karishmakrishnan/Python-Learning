str1 = "Hello World"

for i in range(len(str1)):
    print(str1[i])
print(str1[-1])

print(str1[0:5])
print(str1[:7])
print(str1[::2])

customer_name = " kARISHMA kRISHNAN "

print(customer_name.strip())
print(customer_name.upper())
print(customer_name.strip().title())
print(customer_name.strip().capitalize())
print(customer_name.find("sulo"))

def start_etl():
    print("ETL Process Started")

# start_etl()

# Output:

# ETL Process Started
def validate_table(table_name):
    print("Validating table:", table_name)

validate_table("Customers")

def calculate_difference(source_count, target_count):
    return source_count - target_count

# Function call:

difference = calculate_difference(1500, 1450)

print(difference)

# Output: 50

def migration_status(table, source_count, target_count):
    print(table, source_count, target_count)

# We can call it using keyword arguments:

migration_status(target_count=950, table="Customers", source_count=1000)


def total_records(*counts):
    return sum(counts)

# Function call:

result = total_records(1000, 1500, 2000, 500)

print(result)

def employee_details(**kwargs):
    print(kwargs.get("name"))
    print(kwargs.get("role"))

# Function call:

employee_details(name="Karishma", role="DBA")

# Output:

# Karishma

# DBA

def function_name(*args, **kwargs):
    pass
# The *args parameter comes before **kwargs.

multiply  = lambda  num, num1: num*num1
check_even = lambda num: "Even" if num % 2 == 0 else "Odd"