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
even = [n for n in l1 if n%2 == 0]
print(even)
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

l2 = [-1,2,-3,45,-45,5,6,7]
l2_neg = []
for n in l2:
    if n < 0:
        l2_neg.append(0)
    else:
        l2_neg.append(n)
print(l2_neg)
# 5. Split a list into values below a target and values greater than or equal to it. 

target = 5
l3 = [1,2,3,4,5,6,7,8,9,10]

below = []
greater = []

for n in l3:
    if n < target:
        below.append(n)
    if n >= target:
        greater.append(n)
print("below: ", below)
print("greater: ", greater)
# 6. Given a list of names, return only names whose length is greater than 5. 
names = ['rahul', 'karthik', 'govind', 'rithu']

new_names = [name for name in names if len(name) > 5]
print(new_names)
# Level 2 — Medium: Practical list manipulation 

# 7. Remove all occurrences of a given value from a list in-place. Do not use remove() in a loop. 

l3 = [1,3,4,2,3,4,4,5,6,7,8]
n = 4

l3 = [num for num in l3 if num != n]
print(l3)
# 8. Return the elements at even indexes in a new list. 
l3 = [1,3,4,2,3,4,4,5,6,7,8]
new_l3 = list()
for i in range(len(l3)):
    # if i == 0:
    #     new_l3.append(l3[i])
    if i % 2 == 0:
        new_l3.append(l3[i])
print("Element at even index:", new_l3)
# 9. Break a list into chunks of size k. Example: [1,2,3,4,5], k=2 → [[1,2],[3,4],[5]]. 
l3 = [1,2,3,44,5]
chunkz = []
k = 2
for i in range(0,len(l3), k):
    chunkz.append(l3[i:k+i])
# 10. Interleave two lists. Example: [1,2,3] and ['a','b','c'] → [1,'a',2,'b',3,'c']. Explain how you handle different lengths. 
l1 = [1,2,3]
s1 = ['a','b','c']
interleave = []
for i in range(len(l1)):
    interleave.append(l1[i])
    interleave.append(s1[i])
print(interleave)

# for different length list
l1 = [1, 2, 3, 4, 5]
s1 = ['a', 'b', 'c']

interleave = []

for i in range(max(len(l1), len(s1))):
    if i < len(l1):
        interleave.append(l1[i])

    if i < len(s1):
        interleave.append(s1[i])

print(interleave)

# 11. Find the longest consecutive run of the same value. Example: [1,1,2,2,2,3] → value 2, length 3. 
val = 0
l1 = [1,1,2,2,2,3]
count = 1
large = 0

for i in range(1,len(l1),1):
    if l1[i] == l1[i-1]:
        count += 1
        # print("count=",count)
    if l1[i] != l1[i-1]:
        if count > large:
            large = count
            count = 1
            val = l1[i-1]
            # print(large)
print(f"The longest consecutive number is : {val} and its length is {large}")
# 12. Return a list where each element is the product of all other elements. Do not use division. 

l1 =[ 1,2,3,4,5]
product = []
p = 1
for i  in range(len(l1)):
    for j in range(len(l1)):
        if  i == j:
            continue
        else:
            p *= l1[j]
    product.append(p)
    p = 1
print("Product of all elements: ", product)
