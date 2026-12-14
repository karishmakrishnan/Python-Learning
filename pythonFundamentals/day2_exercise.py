# Level 1 | Easy
# Warm up with basic syntax. For prediction questions, write your prediction before running the code.
# 01  Employee profile
# Create variables for employee ID 1001, name Karishma, salary 75000.50, active True, and manager None. Print each value and its type.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 02  Reassignment and swap
# Store primary and secondary server names. Swap them using one statement, then print before and after.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 03  Type conversion
# Convert the strings "2500", "45.5", and "False" into appropriate integer, float, and Boolean representations. Explain why bool("False") is misleading.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 04  Arithmetic check
# Given 125 databases and 10 per batch, print complete batches, leftover databases, and total batches including a partial batch.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 05  Comparison and logic
# Given CPU=88, memory=72, online=True, blocking=False, print whether CPU > 80 and whether the database is online with no blocking.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 06  Membership
# Given ["CustomerDB", "SalesDB", "FinanceDB"], test whether SalesDB exists and HRDB does not. Check whether "azure" occurs in "AzureSQL01" ignoring case.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 07  Identity vs equality
# Create two separate lists [1,2,3] and a third reference to the first list. Print equality and identity checks; check manager_id is None.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 08  Input and formatting
# Ask for name and monthly salary, convert salary to float, and print a labelled report with two decimal places.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 09  Simple if-elif-else
# Classify a numeric score as High (>=90), Medium (>=60), or Low (<60). Test boundary values 60 and 90.
# # Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# # 10  Basic for and while
# # Print 1 through 10 using for/range; then print even numbers 2 through 10 using while. Explain why the while loop terminates.
# # Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# # -------------------------------------------------------------------------------------------------------------------------------
# 11  Salary calculator
# Read employee ID, name, salary, and increment percentage. Calculate increment and updated salary; print a complete report with two decimal places.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 12  Migration speed
# Read database name, size (GB), and duration (minutes). For positive duration, calculate GB/min and hours. For zero/negative duration, print an error instead of dividing.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 13  Nested migration validation
# Given completed=True, online=True, source_count=250000, target_count=249500, use nested if/else to distinguish incomplete migration, offline database, mismatch, and success.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 14  CPU classification
# Accept CPU usage as float. Reject values outside 0-100. Otherwise classify >=90 Critical, >=75 High, >=50 Moderate, else Normal.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 15  Running batch total
# Loop over [1500,2000,1800,2500,1200]. Print each value, sum the records, and count batches with more than 1800 records.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 16  Break on failure
# Process ["Completed","Completed","Failed","Completed"]. Print each completed batch, stop at first failure, and show how many completed before failure.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 17  Continue invalid IDs
# Loop through [101,None,103,None,105]. Skip missing IDs with continue, print processed IDs, and count skipped records.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 18  Pass behavior
# Predict outputs of break, continue, and pass when i==3 in range(1,6). Run each and explain why the output differs.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 19  Migration percentage
# Given total=150 and migrated=95, calculate progress percentage and remaining databases. Classify progress as Completed (100%), In Progress (>0), or Not Started (0).
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
# 20  While retries
# Simulate retry attempts using a list of statuses ["Failed","Failed","Success"]. Use a while loop with index and a maximum of 3 attempts; stop on Success and print attempt count.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed

# 13  Nested migration validation
# Given completed=True, online=True, source_count=250000,
# target_count=249500, use nested if/else to distinguish incomplete migration, offline database, mismatch, and success.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
completed = True
online   = True
source_count=250000
target_count=249500

if completed:
    print("Migration completed")
if online:
    print("Database is online")
else:
    print("Database is offline")


completed = True
online   = True
source_count=250000
target_count=249500
# completed = False
if completed:   # if True: nested if 
    if source_count == target_count:  #false
        print("Migraion Success")
    else:
        print("Migration is not successfull and the count diffrence is: ", source_count-target_count)
    print("MIgration Failed")

# 14  CPU classification
# Accept CPU usage as float. Reject values outside 0-100. -56 
# Otherwise classify >=90 Critical, >=75 High, >=50 Moderate, else Normal.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
cpu_usage = float(input("Enter the cpu usage: "))
# print(cpu_usage)
if cpu_usage >= 0 and cpu_usage <=100: #
    print("Accepted CPU Range!!!")
    if cpu_usage >= 90:
        print("Critical State")
    elif cpu_usage >=75:
        print("High Usage")
    elif cpu_usage >= 50:
        print("Moderate Usage")
    else:
        print("Normal State")
else:
    print("Value outside the accepted range, REJECTED!!")
    cpu_usage  = 0

#  15  Running batch total
# Loop over [1500,2000,1800,2500,1200]. Print each value, sum the records, and count batches with more than 1800 records.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed

batch_total = [1500,2000,1800,2500,1200] 

sum = 0
count = 0

for batch in batch_total:  # for val in vals
    print("Batch values: ", batch)
    sum += batch # sum = sum+batch sum = 0+1500 --1500+2000+1800+2500
    if batch > 1800:
        count += 1  
print(f"The Sum of record is {sum}") #prin
print(f"The batch with more that 1800: {count}")

# 16  Break on failure
# Process ["Completed","Completed","Failed","Completed"]. 
# Print each completed batch, stop at first failure, and show how many completed before failure.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed
#            0           1          2         3
process = ["Completed","Completed","Failed","Completed"]    #range(start=0, stop, step=1) range(1,6,1) --> 1,2,3 range(4)
count = 0
for batch in range(len(process)):  
    if process[batch] == "Completed":
        print(f"The batch {batch+1} is completed")
        count += 1
    if process[batch]  == "Failed":
        print("Batch proccessing failed")
        break;
print(f"The completed batch count before failure: {count}")

# 17  Continue invalid IDs
# Loop through [101,None,103,None,105]. Skip missing IDs with continue, print processed IDs, and count skipped records.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed


IDs = [101,None,103,None,105]
count = 0
for id in IDs:
    if id is None:
        count += 1
        continue
    else:
        print(f"The ID {id} is proccessed")
print(f"There are {count} missing IDs")

# 18  Pass behavior
# Predict outputs of break, continue, and pass when i==3 in range(1,6). Run each and explain why the output differs.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed

# for i range(9):
#     pass


for i in range(1,6): # 1-5 it will iterate
    pass # pass will skip the loop
    if i > 3:
        print(i) # print once condition is met
    if i == 3:
        continue # skip the step once the condition is met
    if i == 4:
        break  # break from the loop and go out of it

# 19  Migration percentage
# Given total=150 and migrated=95, calculate progress percentage and remaining databases.
# Classify progress as Completed (100%), In Progress (>0), or Not Started (0).
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed

total_db = 150
migrated = 95
progress_percent = (migrated/total_db)* 100
remaining_db = total_db - migrated

if progress_percent == 100:
    print("Migration completed")
elif progress_percent > 0:
    print(f"Migration is in progress: {progress_percent:.3f}% completed")
else:
    print("Migration is not yet started")

# 20  While retries
# Simulate retry attempts using a list of statuses ["Failed","Failed","Success"]. 
# Use a while loop with index and a maximum of 3 attempts; stop on Success and print attempt count.
# Status: [ ] To do   [ ] Attempted   [ ] Reviewed

max = 3
index = 0
statuses = ["Failed","Failed","Success"]
while index != max:
    for s in statuses:
        index += 1
        if s == "Success":
            print("Attempt Succeeded")
            break


completed = True
online = True
source_count = 250000
target_count = 249500

if completed:
    if online:
        if source_count == target_count:
            print("Migration Successful")
        else:
            print("Migration Failed: Record Count Mismatch")
            print("Difference:", source_count - target_count)
    else:
        print("Database is Offline")
else:
    print("Migration Incomplete")



# if condition: if True:
#     statemt 
# else:
#     statmt