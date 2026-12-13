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
