import json

data = '{"id": 102, "name": "Rahul", "active": true}'

result = json.loads(data) # dictionary is created

print(type(result))
print(result["name"])
print(result["active"])

employee = {
    "id": 101,
    "name": "Karishma",
    "department": {
        "name": "IT",
        "location": "Bangalore"
    }
}

emp_flatering = {
    "id": 101,
    "name": "Karishma",
    "department_name": "IT",
    "department_location": "Bangalore"
}
# finding the nested dictionary
for key,val in employee.items():
    # print(key,val)
    if isinstance(val, dict):
        print("Nested dictionary found")
        print(val)
    else:
        print("Noramal val: ", val)

# flattering the dictionary

flat = {}
for key, val in employee.items():
    if isinstance(val, dict):
        for inner_key,inner_val in val.items():
            flat[key+'_'+inner_key]      = inner_val
    else:
        flat[key] = val

print(flat)