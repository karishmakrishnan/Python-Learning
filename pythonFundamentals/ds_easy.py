# 1. Lists — Create a list of 10 numbers. Print the first three, last three, and every second element using slicing. 
# [start:stop:step]
        # 0,1,2,3,4,5,6,7,8,9
list1 = [1,2,3,4,5,6,7,8,9,10] #list1.max() -->10 min() --1
print(max(list1))
print(min(list1))

print(list1[0:3])
print(list1[7:10])
print(list1[1::2])

# 2. Lists — Write a function that returns the largest and smallest values in a list without using max() or min(). 
# DOnt Repeat Yourself --DRY
def min_max(list2): #[1,2,3,4,5,6,7,8,9,10]
    large = list2[0] # 1
    small = list2[0] #1
    for num in list2:
        if num > large:
            large = num
        if num < small:
            small = num
    print("Small: ", small)
    print("Large: ", large)
    return (small, large)

min_val, max_val = min_max([1,2,3,4,5,6,7,8,9,10, -2, 234])


# 3. Lists — Remove all duplicate values from a list while preserving the original order. 
# [1,2,1,4,6,7,2,8,3,1,3] -->1,2,4,6,7,8,3

list2 = [1,2,1,4,6,7,2,8,3,1,3]  # 
# deduplicate = set(list2)

deduplicate = list()  # l1 = [] {} 
for num in list2:
    if num not in deduplicate:
        deduplicate.append(num)
print("deduplicate:", deduplicate)


# 4. Lists — Reverse a list without using reverse() or slicing with [::-1]. 
 #     -7    -6  -5   -4   -3   -2   -1
 #       0  1  2  3  4  5  6  

list3 = [1, 2, 4, 6, 7, 8, 3]  # -->[3,8,7,6,4,2,1] == len(l3) - 7 ||6, -1, -1    LIS3[i] --->3 

# range(start, stop, step) -->  len(list3) -1 , -1, -1
rev_list = []  #[3,8,]
for i in range(len(list3)  -1, -1,-1):
    rev_list.append(list3[i])
print(rev_list)

# 5. Tuples — Explain the difference between a list and a tuple. Give one practical situation where a tuple is preferable. 

#list is mutable ds and tuple is immutable means we cannot change tuple once it is created, so tuple is usefull where we can keep all the constant value which we dont change
# ()--tuple, [] -- list

# 6. Tuples — Given a tuple of numbers, count how many times a specified value occurs. 
numbers = (11,34,1,11,8,9,11,11)
n = 11
count = 0
for num in numbers:
    if num == n:
        count += 1

print(count)

# 7. Dictionaries — Create a dictionary for an employee with name, role and salary. 
# Add a department key, update salary and safely retrieve a missing key. 

employee = {
    "name" : "Karishma",
    "role" : "Analyst",
    "salary" : 50000,
}

employee["department"] = "IT"
employee["salary"] = 70000
print(employee.get("experience"))
# 8. Dictionaries — Given a dictionary of subject marks, calculate the total and average marks. 

subjects = {
    "math": 90,
    "physics": 85,
    "biology": 95
}
avg_mark = 0
total_mark = 0
count = 0
print(subjects.values())
for value in subjects.values():
    total_mark += value
    count += 1
avg_mark = total_mark//count
print(total_mark)
print(avg_mark)

# 9. Sets — Given two lists, find the common values and the values that appear in only one list. 

l1 = [1,3,5,8,9]
l2 = [6,1,8,88,11,5,2,3]

common = set(l1) & set(l2)
print(common)
combining = set(l1) | set(l2)
print(combining)
present_in_l1 = set(l1) - set(l2)
print(present_in_l1)
inl1_notinl2_inl2_notinl1 = set(l1) ^ set(l2)
print(inl1_notinl2_inl2_notinl1)

# 10. Concepts — Explain mutability, indexing, ordering and duplicate handling for list, tuple, set and dictionary. 

# mutable means - changesble, index - position values starts from 0 ordering means position  set cannot have duplicate dictionary cant have duplicate key
