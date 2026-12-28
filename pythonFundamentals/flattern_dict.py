# Q9. Flatten Nested Dictionary
# Nested JSON | Medium
# Write a recursive function that flattens nested dictionaries using underscore-separated keys.
# Sample input / schema
# employee = {
#   "id": 101, "name": "Karishma",
#   "department": {"name": "IT",
#     "location": {"city": "Bangalore", "country": "India"}}
# }
# Expected result / success criteria
# {"id": 101, "name": "Karishma",
#  "department_name": "IT",
#  "department_location_city": "Bangalore",
#  "department_location_country": "India"}

def flattering_dict(dict1, nested_key=''):
    flatter = {}
    for key, val in dict1.items():
        new_key = nested_key+'_'+key if nested_key else key
        if isinstance(val, dict):
            flatter.update(flattering_dict(val, new_key))
                
        else:
            flatter[new_key] = val
    return flatter

employee = {
  "id": 101, "name": "Karishma",
  "department": {"name": "IT",
    "location": {"city": "Bangalore", "country": "India"}}
}
data = {
    "employee": {
        "address": {}
    }
}
result = flattering_dict(data)
print(result)