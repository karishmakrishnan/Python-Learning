# Q02. Merge overlapping time windows
# Difficulty: Medium  |  Python 3
# Given intervals=[(1,4),(3,6),(8,10),(10,12)], merge overlapping or touching intervals.
# Expected: [(1,6),(8,12)]. Do not mutate the input.

intervals=[(1,4),(3,6),(8,10),(10,12)]
merge = [intervals[0]]

for i in range(1, len(intervals)):
    previous = merge[-1]
    current = intervals[i]
  
    if previous[1] >= current[0] or previous[1] >= current[1]:
            new_interval  = (previous[0], max(previous[1], current[0], current[1]))
            merge[-1] = new_interval
    else:
        merge.append(current)
print(merge)

