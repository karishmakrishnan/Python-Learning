# 1. Create a Dictionary
# Task: Create a dictionary with Name: "Rahul", Age: 25, City: "Pune". Print the entire dictionary.
dict1  = {
    "Name": "Rahul",
    "Age": 25,
    "City": "Pune"
}

print(dict1)

# 2. Access Dictionary Values
# Task: Print only the student name and course.
student = {"name": "Amit", "age": 22, "course": "Python"}
print(student["name"])
print(student["course"])
print(student.keys())
for k in student.keys():
    print(k)

print(student.values())
for v in student.values():
    print(v)

print(student.items())

for k,v in student.items():
    print(k,v)

# Task: Add "department": "IT".
employee = {"name": "John", "salary": 50000}

employee["department"] = "IT"
print(employee)

employee.update(
    {
        "year": 2026,
        "join_date": 2027
    }
)
print(employee)
