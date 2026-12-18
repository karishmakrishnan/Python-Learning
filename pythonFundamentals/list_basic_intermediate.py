# 1. Return the sum of all numbers in a list without using sum(). 
l1 = [13,54,1,4,22,56,3,77,78]
sum = 0
for num in l1:
    sum += num
print("sum= ", sum)

# 2. Create a new list containing only the even numbers. 
l1_even = list()
for num in l1:
    if num % 2 == 0:
        l1_even.append(num)
print("Even number list: ", l1_even)

# 3. Find the index of a given element without using index(). Return -1 if it is absent. 
n = 3
found = -1

for i in range(len(l1)):
    if l1[i] == n:
        #  print(f"Index of {n} is {i}")
        found = i
        break
if found:
    print(f"The index of {n} is {found}")
else:
    print("Value is absent: ", found)






# 4. Replace every negative number with 0, without changing the list length. 

# 5. Split a list into values below a target and values greater than or equal to it. 

# 6. Given a list of names, return only names whose length is greater than 5. 

# Level 2 — Medium: Practical list manipulation 

# 7. Remove all occurrences of a given value from a list in-place. Do not use remove() in a loop. 

# 8. Return the elements at even indexes in a new list. 

# 9. Break a list into chunks of size k. Example: [1,2,3,4,5], k=2 → [[1,2],[3,4],[5]]. 

# 10. Interleave two lists. Example: [1,2,3] and ['a','b','c'] → [1,'a',2,'b',3,'c']. Explain how you handle different lengths. 

# 11. Find the longest consecutive run of the same value. Example: [1,1,2,2,2,3] → value 2, length 3. 

# 12. Return a list where each element is the product of all other elements. Do not use division. 