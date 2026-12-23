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

employee.pop("year")
print(employee)

# 4. Update a Dictionary
# Task: Update the price to 50000.
employee["salary"] = 770000
product = {"name": "Laptop", "price": 45000}

# 5. Remove a Key
# Task: Remove the "city" key.
student = {"name": "Raj", "age": 23, "city": "Mumbai"}
student.pop("city")
# 6. Check Whether a Key Exists
# Task: Check whether "salary" exists.
if 'salary' in employee.keys():
    print("Key is present")
# employee = {"name": "Sam", "salary": 60000}
# Expected output: Salary key exists
# 7. Print All Keys and Values
# Task: Use a for loop to print every key and value.
student = {"name": "Ravi", "age": 24, "course": "SQL"}
print(student.items())

text = "programming"
char_count = {}

for s in text:

    if s not in char_count:
        char_count[s] = 1
    elif s in char_count:
        char_count[s] += 1

print(char_count)

# 9. Count Word Frequency
# Task: Count occurrences of each word.
sentence = "python sql python azure sql python"
# Expected output: {'python': 3, 'sql': 2, 'azure': 1}

text_list = sentence.split()
print(text_list)

word_count =  {}

for w in text_list:
    if w not in word_count:
        word_count[w] = 1
    elif w in word_count:
        word_count[w] += 1
print(word_count)
