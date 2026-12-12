# Build a console application that calculates salary after an increment.
# Tasks
# 1. Read employee name, employee ID, current salary, and increment percentage using input().
# 2. Convert ID to int and numeric amounts to float.
# 3. Compute increment = salary * percentage / 100.
# 4. Compute updated salary = salary + increment.
# 5. Print a report using f-strings with money to two decimal places.
# Expected result / checks
# Sample input: Karishma, 1001, 75000, 10. Expected increment: 7500.00; updated salary: 82500.00. Report should show employee name, ID, original salary, percentage, increment, updated salary.


emp_id = ""
emp_name = ""
current_salary = 0.0
increment_percent  = 0

emp_id  = int(input("Please Enter Employ ID: "))
emp_name = input("Please Enter Employee Name: ")
current_salary = float(input("Current salary: " ))
increment_percent = int(input("What is increment %: "))

increment = current_salary * increment_percent / 100
updated_salary = current_salary + increment

print(f"The updated salary of employee {emp_name} is {updated_salary:.2f}")




