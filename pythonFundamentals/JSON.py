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
employee = {
    "id": 101,
    "address": {
        "city": "Bangalore",
        "pincode": 560001
    }
}

flat = {}
for key, val in employee.items():
    if isinstance(val, dict):
        for inner_key,inner_val in val.items():
            flat[key+'_'+inner_key]      = inner_val
    else:
        flat[key] = val

print(flat)

# flaterrig the nested nested dict
data = {
    "id": 101,
    "employee": {
        "name": "Karishma",
        "address": {
            "city": "Bangalore",
            "pincode": 560001
        }
    }
}
nested_flat = {}
for key, val in data.items():
    if isinstance(val, dict):
        for inner_key, inner_val in val.items():
            if isinstance(inner_val, dict):
                for k, v in inner_val.items():
                    nested_flat[key+'_'+inner_key+'_'+k] = v
            else:
                nested_flat[key+'_'+inner_key]  = inner_val
    else:
        nested_flat[key] = val
print(nested_flat)