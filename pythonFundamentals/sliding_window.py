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
# variable length sliding window
nums = [2, 1, 5, 2, 3, 2]
target = 7

left = 0
right = 0
window_sum = 0
min_length = float('inf')

while right < len(nums) and left < len(nums):
    # window_sum += nums[right]
    if window_sum >= target:
        min_length = min(min_length, right - left +1)
        # print(left, right)
    while window_sum >= target and left < len(nums):
        window_sum -= nums[left]
        left += 1
    while window_sum <= target and right < len(nums):
        window_sum += nums[right]
        right += 1
    

print(f"The minimum length of sum {target} is {min_length}")
# correct solution
nums = [2, 1, 5, 2, 3, 2]
target = 7

left = 0
right = 0
window_sum = 0
min_length = float('inf')

while right < len(nums):

    window_sum += nums[right]

    while window_sum >= target:

        min_length = min(min_length, right - left + 1)

        window_sum -= nums[left]
        left += 1

    right += 1

if min_length == float('inf'):
    print("No valid subarray found")
else:
    print(f"The minimum length for target {target} is {min_length}")