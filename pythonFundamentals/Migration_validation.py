# Given data / starter
# database_name = "CustomerDB"
# source_records = "150000"
# target_records = "150000"
# source_database_size = "2500"
# target_database_size = "2450"
# migration_duration = "45.5"
# allowed_downtime = 60
# database_online = True
# migration_completed = True
# approved_databases = ["CustomerDB", "FinanceDB", "SalesDB"]

# Tasks
# 1. Convert source_records and target_records to int; sizes and migration duration to float.
# 2. Check record counts match.
# 3. Check database_name belongs to approved_databases.
# 4. Check migration duration <= allowed downtime.
# 5. Check migration completed, database online, and record counts match.
# 6. Calculate source size minus target size.
# 7. Set migration_successful to True only if completed, online, counts match, approved, and within downtime.
# 8. Print a formatted validation report with each check and size difference.
# Expected result / checks
# Expected: counts match True; approved True; downtime within limit True; size difference 50.00 GB; migration_successful True. 
# This is a simplified exercise, not full production sign-off.
database_name = "CustomerDB"
source_records = "150000"
target_records = "150000"
source_database_size = "2500"
target_database_size = "2450"
migration_duration = "45.5"
allowed_downtime = 60
database_online = True
migration_completed = True
approved_databases = ["CustomerDB", "FinanceDB", "SalesDB"]

source_records = int(source_records)
target_records = int(target_records)
source_database_size  = float(source_database_size)
target_database_size = float(target_database_size)
migration_duration  = float(migration_duration)
is_match = source_records == target_records
is_approved = database_name in approved_databases
is_allowded = migration_duration <= allowed_downtime
print(f"Migration completed: {migration_completed} and database online: {database_online} and record count matches: {is_match}")
# 7. Set migration_successful to True only if completed, online, counts match, approved, and within downtime.
# 8. Print a formatted validation report with each check and size difference.
scr_targt_diff = source_database_size - target_database_size
migration_successful = True if (migration_completed == True) and (database_online == True) and (is_match == True) and (is_approved == True) and (is_allowded  == True) else False
print(f"The migration was completed: {migration_successful}")

