# Q10. Compare source and target counts
# Difficulty: Medium  |  Python 3
# Given source={"A":10,"B":5} and target={"A":9,"C":2},
# return all keys with mismatched counts, treating missing keys as zero.
# Expected {"A":(10,9),"B":(5,0),"C":(0,2)}.


source={"A":10,"B":5}
target={"A":9,"C":2}

counts = {}

for key in source.keys():
    if key not in counts and source.get(key, 0) != target.get(key, 0):
        pair = (source.get(key, 0), target.get(key, 0))
        counts[key] = pair

for key in target.keys():
    if key not in counts and source.get(key, 0) != target.get(key, 0):
        pair = (source.get(key, 0), target.get(key, 0))
        counts[key] = pair 
print(counts)

# simplified solution

source = {"A": 10, "B": 5}
target = {"A": 9, "C": 2}

counts = {}

for key in source.keys() | target.keys():

    source_count = source.get(key, 0)
    target_count = target.get(key, 0)

    if source_count != target_count:
        counts[key] = (source_count, target_count)

print(counts)