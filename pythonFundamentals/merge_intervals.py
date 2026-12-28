# Q5. Merge Overlapping Intervals
# Sorting and Intervals | Medium
# Merge all overlapping intervals. Assume each interval has start <= end.
# Sample input / schema
# intervals = [[1, 3], [2, 6], [8, 10], [9, 12]]
# Expected result / success criteria
# [[1, 6], [8, 12]]

intervals = [[1, 3], [2, 6], [8, 10], [9, 12]]

intervals.sort(key=lambda x: x[0])
print(intervals)
    
merged = [intervals[0]]

for i in range(1,len(intervals)):
    current = intervals[i]
    last =  merged[-1]
    # print(last)
    if last[1] >= current[0] or last[1] >= current[1]:
        pair = [last[0],max(last[1], current[1])]
        if pair[0] > merged[-1][0] or pair[0] > merged[-1][1] and pair[1] > merged[-1][1]:
            merged.append(pair)
        else:
            merged[-1] = [merged[-1][0], max(merged[-1][1], pair[1])]
    else:
        merged.append(current)
print(merged)
