# Q06. Flatten nested JSON paths
# Difficulty: Hard  |  Python 3
# Flatten nested dictionaries into dot-separated keys. 
# Input {"user":{"id":2,"city":"BLR"},"active":True}; 
# expected {"user.id":2,"user.city":"BLR","active":True}. 
# Treat lists as atomic values; preserve empty dictionaries as {} at their path.



data = {"user":{"id":2,"city":"BLR"},
         "active":True}


def flattern_Json(data, parent_key = ""):
    print(type(data))
    print(data)
    json_dict = {}
    for key, value in data.items():
        new_key = parent_key+'.'+key if parent_key else key
        if isinstance(value, dict):
                json_dict.update(flattern_Json(value,new_key))
        else:
            json_dict[new_key] = value
    return json_dict


print(type(data))
print("Flattern json: ", flattern_Json(data))


 