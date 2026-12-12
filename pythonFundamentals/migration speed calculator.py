# Tasks
# 1. Read database name, size in GB, and duration in minutes.
# 2. Convert size and duration to float.
# 3. Calculate average speed in GB/min and duration in hours.
# 4. Print formatted report with two decimal places.
# 5. Assume duration > 0.
# Expected result / checks
# Sample input: CustomerDB, 2500 GB, 45.5 minutes. Expected: 54.95 GB/min; 0.76 hours.

db_name = ""
size = 0
duration = 0

db_name = input("What is the DB name: ")
size = float(input("Enter the size in GB: "))
duration = float(input("Enter the duration in minutes: "))

avg_speed = size/duration
duration_in_hours = duration/60

print(f"The DB migration for {db_name} had average speed {avg_speed:.2f} GB/min and taken {duration_in_hours:.2f} hours.")

