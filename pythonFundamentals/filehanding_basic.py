
try:
    file = open('C:\\Users\\karishma.k.krishnan\\Desktop\\Python\\pythonFundamentals\\filehandling\\text.txt','r')
    data = file.read()
except FileNotFoundError:
    print("The file is not present in the mentioned path")
except SyntaxError:
    print("Please check the syntax error for the path in code")
except NameError:
    print("Please check id the variable is defined")
else:
    print("File is getting opened")
print(data)
file.close()

# using with open() for atumatic file closing
print("Using with open")
with open('C:\\Users\\karishma.k.krishnan\\Desktop\\Python\\pythonFundamentals\\filehandling\\text.txt','r') as file_read:
    data = file_read.read()
    print(data)
# we are not closing the file manually/better approach for the real world python programming

# write data to file, if file is not present it will be created
with open('C:\\Users\\karishma.k.krishnan\\Desktop\\Python\\pythonFundamentals\\filehandling\\validation.txt', 'w') as validationfile:
    validationfile.write('Source Count = 1000')
    validationfile.write('Target Count =   12000')
    # data = validationfile.read() will get error as file is not opening in read mode
    print(data)
with open('C:\\Users\\karishma.k.krishnan\\Desktop\\Python\\pythonFundamentals\\filehandling\\validation.txt', 'r') as validation_read:
    data = validation_read.read()
    print(data)
# adding the content to the end of a file using 'a'(append)
with open('C:\\Users\\karishma.k.krishnan\\Desktop\\Python\\pythonFundamentals\\filehandling\\validation.txt', 'a') as validation_update:
    validation_update.write("\nThe validation is not passed\n")
    validation_update.write("There is mismatch identified\n")

with open('C:\\Users\\karishma.k.krishnan\\Desktop\\Python\\pythonFundamentals\\filehandling\\validation.txt', 'r') as validation_read:
    data = validation_read.read()
    print(data)

with open('C:\\Users\\karishma.k.krishnan\\Desktop\\Python\\pythonFundamentals\\filehandling\\validation.txt', 'r') as file:
    data = file.readline()
    file.seek(0) # go to the 0th line 
    data1 = file.readlines()

    print(data)
    print(data1)

with open('C:\\Users\\karishma.k.krishnan\\Desktop\\Python\\pythonFundamentals\\filehandling\\user.txt') as file:
    for line in file:
        print(line.strip())

# ETL using file
with open("employees.txt", "r") as source:
    with open("updated_employees.txt", "w") as target:

        for line in source:
            employee = line.strip().split(",")

            emp_id = employee[0]
            emp_name = employee[1]
            salary = int(employee[2])

            updated_salary = salary * 1.10

            new_record = f"{emp_id},{emp_name},{updated_salary}\n"

            target.write(new_record)

# ETL with filtering
with open("employees.txt", "r") as source:
    with open("filtered_employees.txt", "w") as target:

        for line in source:
            employee = line.strip().split(",")

            emp_id = employee[0]
            emp_name = employee[1]
            salary = int(employee[2])

            if salary > 50000:
                updated_salary = salary * 1.10

                new_record = f"{emp_id},{emp_name},{updated_salary}\n"

                target.write(new_record)

# error handling in ETLwith open("employees.txt", "r") as source:

    for line in source:

        employee = line.strip().split(",")

        emp_name = employee[1]

        try:
            salary = int(employee[2])
            print(emp_name, salary)

        except ValueError:
            print(f"Invalid salary for {emp_name}")