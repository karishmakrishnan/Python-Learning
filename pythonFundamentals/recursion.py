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




employee = {
    "id": 101,
    "name": "Karishma",
    "department": [{"name": "IT","location": "Bangalore"}]
}
data = {
    "order_id": 1001,
    "customer": {
        "name": "Rahul",
        "address": {
            "city": "Mumbai",
            "state": "Maharashtra"
        }
    },
    "amount": 2500
}


# flattering the list of dict

def flatten_jsons(data,parent_key=""):
    flat = {}
    for key, val in data.items():
        new_key = parent_key+'_'+key if parent_key else key

        if isinstance(val, dict):
            flat.update(flatten_jsons(val, new_key))
        elif isinstance(val, list):
            for index, value in enumerate(val):
                list_key = f"{new_key}_{index}"
                if isinstance(value, dict):
                    flat.update(flatten_jsons(value,list_key))
        else:
            flat[new_key] = val
    return flat

new_dict = flatten_jsons(employee)
print(new_dict)
result  = flatten_jsons(data)
print(result)