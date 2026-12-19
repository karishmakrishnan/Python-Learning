# Reverse a list without using reverse() or slicing.
l1 = [1,4,1,5,6,7,1,3,4]
reverse = []
for i in range(len(l1) -1, -1, -1):
    reverse.append(l1[i])
print(reverse)
# Find the second-largest element in a list.
second = l1[0]
first = l1[0]
for num in l1:
    if num > second and num < first:
        second = num
    if num > second and num > first:
        second = first
        first = num
        # second = first
print(f"Seconf largest = {second} and first largest= {first}")
# Remove duplicates from a list while maintaining insertion order.
l1 = [1,4,1,5,6,7,1,3,4]
dedup = []
for num in l1:
    if num not in dedup:
        dedup.append(num)
print("Duplicated list: ", l1)
print("deduplicated list: ",dedup)
# Count the frequency of each element.
frequncy = {}
for num in l1:
    if num not in frequncy:
        frequncy[num] = 0
    if num in frequncy:
        frequncy[num] += 1
print("Frequncy of each element: ", frequncy)
# Find the sum of all even numbers in a list.
l1 = [1,4,1,5,6,7,1,3,4]
sum  = 0
for num in l1:
    if num%2 ==  0:
        sum += num
print("sum of all even numbers:", sum)
# Separate even and odd numbers into two lists.
even = []
odd = []
for num in l1:
    if num%2 == 0:
        even.append(num)
    else:
        odd.append(num)
print("Even list :", even)
print("Odd List: ", odd)
# Find common elements between two lists.
l1 = [1,2,3,4,5]
l2 = [1,3,6,7,8,9,2]
common = []
for num in l1:
    if num in l2 and num not in common:
        common.append(num)
print("ommon elements between two lists: ", common)
# Find the missing number in a list containing numbers from 1 to N.
l1 = [1,2,3,5,6,7,8,10]
missing = []
for i in range(1, len(l1)):
    if l1[i] - l1[i-1] != 1:
        missing.append(l1[i-1]+1)
print("The missing from the list 1 to 10: ", missing)
# Move all zeros to the end of a list without changing the order of other elements.
# Find all pairs whose sum equals a given target.
# Rotate a list to the right by K positions.
# Find the intersection of two lists without duplicates.
# Find the third-largest distinct element.
# Merge two sorted lists without using sort().
# # Find the longest consecutive sequence in a list.