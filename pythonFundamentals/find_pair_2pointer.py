# Given a sorted list of integers and a target, return zero-based indices of two distinct elements whose sum is the target.
#  Return None if absent. Aim for O(n).
# Sample input / schema
# nums = [1, 2, 4, 6, 8, 9]
# target = 10
# Expected result / success criteria
# (0, 5)
nums = [1, 2, 4, 6, 8, 9]
target = 10

left = 0
right = len(nums) - 1

result = []

while left < right:

    if nums[left] + nums[right] < target:
        left += 1
    if nums[left] + nums[right] > target:
        right -= 1
    elif nums[left] + nums[right] == target:
        pair  = ((left, right))
        result.append(pair) 
        left += 1
        right -= 1

if result:
    for pair in result:
        print(pair)
else:
    print("No Pair Found")