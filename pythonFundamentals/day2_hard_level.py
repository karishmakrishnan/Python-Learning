# Given batch sizes [1000,0,1250,-5,1800], process positive batches only, 
# skip zero batches, stop on a negative size, 
# and print processed count and total records. Explain which batches were not processed.

batch_sizes = [1000,0,1250,-5,1800]

for batch in range(len(batch_sizes)):
    if batch_sizes[batch] > 0:
        print(f"The batch {batch} for size {batch_sizes[batch]} processed")
    elif batch_sizes[batch] == 0:
        continue
    elif batch_sizes[batch] < 0 :
        print(f"Negative batch identified and STOPPING the processing ")
        break

# Given database approved list, 
# source/target counts, online flag, completion flag,
# and downtime, print each validation result and an overall Boolean. 
# Use a single combined condition for overall success.
approved_list = ['cstdb', 'rptdb', 'hrdb']
src_cnt = 10
tag_cnt = 10
db_online = True
Migration_completion = True
downtime_in_min = 60

db_name  = 'hrdb'
migration_time = 30

if db_name in approved_list:
    if db_online:
        if migration_time < downtime_in_min:
            if Migration_completion:
                if src_cnt == tag_cnt:
                    print("All the migrations are completed")
                    print("The data migration completed Successfully")
                else:
                    print("In progress with migration of count ", src_cnt - tag_cnt)

# Compare two environments
# Given source counts [100,200,300,400] and
# target counts [100,190,300,390], use range and
# indexing to report mismatched batch numbers,
# difference per batch, and total difference.

source_count = [100,200,300,400]
target_count = [100,190,300,390]
sum_of_bact_diff = 0
for i in range(len(source_count)):
    if(source_count[i] == target_count[i]):
        print("Batches are matching")
    else:
        difference = source_count[i] - target_count[i]
        sum_of_bact_diff += difference
        print(f"For the batch {i} the misscount is {difference}")
print("Total difference: ", sum_of_bact_diff)

# 25  Daily ingest target
# Given daily counts [900,1100,0,1500,1250], 
# print days below a target of 1000; skip zero-record days as missing data, 
# and calculate average over valid days only.

daily_count = [900,1100,0,1500,1250]
day = 0
for target in daily_count:
    if target < 1000:
        print("Target:", target)
    if target == 0:
        continue

# First failed quality check
# Given checks [True,True,True,False,True], 
# stop at the first False using break; 
# print its 1-based position and how many checks passed.

checks = [True,True,True,False,True]

i = 0
count = 0
while i < len(checks):
    if checks[i]:
        count += 1
        print(f"The check {i+1} passed")
    else:
        break
    i += 1
print(f"The total number of check passed: {count}")