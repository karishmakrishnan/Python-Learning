# find max sum of consicutive element in a list 
nums = [4, 2, 1, 7, 8, 1, 2, 8]
k = 3

window_sum = sum(nums[:k])
max_sum = window_sum
right = k 
while right < len(nums):
    window_sum = window_sum - nums[right - k] + nums [right]
    if window_sum > max_sum:
        max_sum = window_sum
    right += 1
print(f"The max sum of {k} consicutive is {max_sum}")
# Find the maximum average of K consecutive elements
nums = [1, 12, -5, -6, 50, 3]
k = 4

window_avg = sum(nums[:k])
max_avg = window_avg
right = k
while right < len(nums):
    window_avg = window_avg - nums[right - k] + nums[right]
    max_avg = max(window_avg, max_avg)
    right += 1
max_avg = max_avg/4
print(f"The maximum avg of {k} consicutive element is {max_avg}")