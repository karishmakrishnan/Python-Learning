# Q8. First Occurrence
# Binary Search | Medium
# Return the index of the first occurrence of a target in a sorted list with duplicates. Return -1 if absent; aim for O(log n).
# Sample input / schema
# nums = [1, 2, 2, 2, 3, 4, 5]
# target = 2
# Expected result / success criteria
# 1

def first_occurance(nums, target):
    for num in nums:
        if num == target:
            return nums.index(num)
    return -1

nums = [1, 2, 2, 2, 3, 4, 5]
target = 6

result = first_occurance(nums,target)
print(result)
