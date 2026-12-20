# Find the minimum length of a contiguous subarray whose sum is at least 8.
nums = [1, 4, 4, 2, 3, 1, 5]
target = 8

right = 0
left  = 0
window_sum = 0
min_length = float('inf')

while right < len(nums):
    window_sum += nums[right]

    while window_sum >= target:
        min_length = min(min_length, right - left + 1)
        window_sum -= nums[left]
        left += 1
    # while window_sum <= target:
    #     min_length = min(min_length, right - left +1)
    #     window_sum += nums[right]
    right += 1
if min_length == float('inf'):
    print("No sub array found")
else:
    print(f"The subarray of {target} is of minimum length {min_length}")