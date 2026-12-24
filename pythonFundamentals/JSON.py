import json

data = '{"id": 102, "name": "Rahul", "active": true}'

result = json.loads(data) # dictionary is created

print(type(result))
print(result["name"])
print(result["active"])
