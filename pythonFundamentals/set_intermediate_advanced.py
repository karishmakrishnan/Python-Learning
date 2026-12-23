# Find duplicate elements in a list using a set.

l1 = [1,1,2,3,4,5,3,5,4]
seen = set()
duplicate = set()

for num in l1:
    if num in seen:
        duplicate.add(num)
    seen.add(num)
print(f"The duplicate element in list: {l1} are {duplicate}")

# Find elements appearing in exactly one of three sets.
s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}
s3 = {4, 6, 7, 8}
difference = set()

for num in s1:
    if num not in s2 and num not in s3:
        difference.add(num)
for num in s2:
    if num not in s1 and num not in s3:
        difference.add(num)
for num in s3:
    if num not in s2 and num not in s1:
        difference.add(num)
print("Find elements appearing in exactly one of three sets: ", difference)

# Find elements common to three sets.
s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}
s3 = {4, 6, 7, 8}
common = set()
for num in s1:
    if num in s2 and num  in s3:
        common.add(num)

print("Find elements common to three sets: ", common)
# Find missing integers within a given range.
nums = {1, 2, 4, 6, 8}

start = 1
end = 10

missing = set()
for num in range(start,end+1):
    if num not in nums:
        missing.add(num)
print("Find missing integers within a given range", missing)
# Check whether two lists contain the same unique elements.
l1 = [1, 2, 2, 3, 4]
l2 = [4, 3, 2, 1, 1]
set1_unique = set()
set2_unique = set()

for num in l1:
    set1_unique.add(num)
for num in l2:
    set2_unique.add(num)

if set1_unique == set2_unique:
    print("The two lists contain the same unique elements", set1_unique, set2_unique)
else: 
    print("Doesn't satisfy the condition")

# Find unique pairs whose sum equals a target.

nums = [1, 2, 3, 4, 5, 6, 2, 4]
target = 6

seen = set()
pairs = set()

for num in nums:
    compliment = target - num
    if compliment in seen and ((compliment, num)) not in pairs:
        pairs.add((num, compliment))
    seen.add(num)
print("Unique pairs whose sum equals a target", pairs)
nums = [1, 2, 3, 4, 5, 6, 2, 4]
target = 6

seen = set()
pairs = set()

for num in nums:
    compliment = target - num

    if compliment in seen:
        pair = (min(num, compliment), max(num, compliment))
        pairs.add(pair)

    seen.add(num)

print("Unique pairs:", pairs)
# Find the longest sequence of consecutive integers using a set.
nums = [100, 4, 200, 1, 3, 2]

num_set = set(nums)

consecutive = set()
for num in num_set:
    if num+1 in num_set or num -1 in num_set:
        consecutive.add(num)
print("Consecutive elements:", consecutive)
# Find all elements appearing in at least two of three sets.

