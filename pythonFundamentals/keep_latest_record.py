# Keep only the latest record by updated_at for each id. Dates use YYYY-MM-DD. Preserve first-seen customer ID order.
# Sample input / schema
# records = [
#  {"id": 101, "name": "A", "updated_at": "2026-01-01"},
#  {"id": 102, "name": "B", "updated_at": "2026-01-02"},
#  {"id": 101, "name": "A1", "updated_at": "2026-01-05"},
#  {"id": 102, "name": "B1", "updated_at": "2026-01-03"}
# ]
# Expected result / success criteria
# [{"id": 101, "name": "A1", "updated_at": "2026-01-05"},
#  {"id": 102, "name": "B1", "updated_at": "2026-01-03"}]


import datetime as d

records = [
 {"id": 101, "name": "A", "updated_at": "2026-01-01"},
 {"id": 102, "name": "B", "updated_at": "2026-01-02"},
 {"id": 101, "name": "A1", "updated_at": "2026-01-05"},
 {"id": 102, "name": "B1", "updated_at": "2026-01-03"}
]

def compare(data1, data2):
    converted_time1 = d.datetime.strptime(data1,"%Y-%m-%d")
    converted_time2 = d.datetime.strptime(data2, "%Y-%m-%d")

    latest_time = data1 if converted_time1 > converted_time2 else data2

    return latest_time
latest_data = []
latest_update = ""
for i in range(len(records)):
    current = records[i]
    for j in range(i+1, len(records)):
        match_val = records[j]
        if current['id'] == match_val['id']:
            latest_update = str(compare(current["updated_at"], match_val["updated_at"]))
            if current["updated_at"] == latest_update:
                latest_data.append(current)
                break
            else:
                latest_data.append(match_val)
                break
print(latest_data)

records = [
 {"id": 101, "name": "A", "updated_at": "2026-01-01"},
 {"id": 102, "name": "B", "updated_at": "2026-01-02"},
 {"id": 101, "name": "A1", "updated_at": "2026-01-05"},
 {"id": 102, "name": "B1", "updated_at": "2026-01-03"}
]


def latest_customer_records(records):
    latest_records = {}

    # Your logic here
    for record in records:
        customer_id = record["id"]
        update_time = record["updated_at"]
        if customer_id not in latest_records:
            latest_records[customer_id] = record

        elif latest_records[customer_id]["updated_at"] < update_time:
            latest_records[customer_id] = record

    return list(latest_records.values())

new_list = latest_customer_records(records)
print(new_list)