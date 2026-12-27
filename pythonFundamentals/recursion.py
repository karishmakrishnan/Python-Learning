# recursion
# function callling itself 
def count(n):
    if n == 0:
        return 
    print(n)
    count(n - 1)

count(5)
# Recursive call: The function calls itself.
# Base case: The condition that stops recursion.

def flatten_json(data,parent_key=""):
    flat = {}
    for key, val in data.items():
        new_key = parent_key+'_'+key if parent_key else key

        if isinstance(val, dict):
            flat.update(flatten_json(val, new_key))
        else:
            flat[new_key] = val
    return flat

employee = {
    "id": 101,
    "name": "Karishma",
    "department": {
        "name": "IT",
        "location": "Bangalore"
    }
}

new_dict = flatten_json(employee)
print(new_dict)