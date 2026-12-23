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


# Find elements common to three sets.
# Find missing integers within a given range.
# Check whether two lists contain the same unique elements.
# Find unique pairs whose sum equals a target.
# Find the longest sequence of consecutive integers using a set.
# Find all elements appearing in at least two of three sets.

