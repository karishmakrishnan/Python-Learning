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

def flattering_dict(dict1, key=''):
    flatter = {}
    for key, val in dict1.items():
        if isinstance(val, dict):
            for nested_key,nested_val in val.items():
                new_key = key+'_'+nested_key
                new_dict = flattering_dict(val, nested_key)
                flatter.update(new_dict)
        else:
            flatter[key] = val
    return flatter

employee = {
  "id": 101, "name": "Karishma",
  "department": {"name": "IT",
    "location": {"city": "Bangalore", "country": "India"}}
}
result = flattering_dict(employee)