set1 = {1,"3", 8, 8}
print(set1)
print(type(set1))

list1 = [] #orderd
set1 = {} # diction
s1 = set()

# &--intersection, |--union, - difference, ^ --> semetric difference

# Find the union of two sets without using union().
s1 = {1,2,3,4,5} # {1,2,3,4,5,6,8}
s2 = {8,2,4,6,2}
result = set()
for num in s1: #1 2
    for n in s2: #
        if num not in result or n not in result:
            result.add(num)
            result.add(n)
print(result) ##--O(n^2)

# for num in s1:
#     # if num in s2 or num not in result:
#     #     result.add([num])
#     # elif num in s1 or num not in result:
#     #     result.add([num])
#     print(num)
# print(result)
# Find their intersection without using intersection(). #{4,2}
result = set()
for num in s1: #1 2
    if num in s2:
        result.add(num)
print(result) ##--O(n^2)
# Find the difference between two sets.
s1 = {1,2,3,4,5,5} # {1,2,3,4,5,6,8}
s2 = {1,8,2,4,6,2} # {1,3,5}
result  =  set()
for num in s1:
    if num not in s2:
        result.add(num)
print(result)
# Find the symmetric difference.
#{1,3,5,8,6}
result  =  set()
for num in s1:  #O(n)
    if num not in s2:
        result.add(num)
for num in s2: # O(n)
    if num not in s1:
        result.add(num)
print(result)
# Check whether one set is a subset of another. {1,2,4} {9},
set1 = {1,2,3,4}
set2 = {2,3,5}
is_subset = True
for num in set2:
    if num not in set1:
        is_subset = False
        break
if is_subset:
    print(f"The set {set2} is subset of {set1}")
else:
    print("The sets are not subset!!")
    
# {2},{4},{1,2},{1,4},   {2,4}
# Check whether two sets are disjoint.
source_ids = {101, 102, 103}
target_ids = {104, 103, 106}
 
print(source_ids.isdisjoint(target_ids))
is_disj = True
for num in source_ids:
    if num in target_ids:
        is_disj = False
        break
print("Is disjoint: ", is_disj)
# Remove all elements from one set that also exist in another.
source_ids = {101, 102, 103}
target_ids = {104, 103, 106}
result = set()
for num in source_ids:
    if num not in target_ids:
        result.add(num)
print("Source after removing the ID in target: ", result)
# Find the unique vowels present in a string.

str1 = "Data Engineering" # a e i o u
# vowel = ['a','e','i', 'o','u']
s1 = set()

for letter in str1:
    if letter in ['a','e','i', 'o','u']: # letter == 'a'
        s1.add(letter)
print(s1)