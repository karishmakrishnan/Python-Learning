# Find a pair with the target sum
nums = [1, 3, 4, 6, 8, 10, 13, 14]
target = 14

right = 0
left = len(nums) - 1
sum  = 0
pair = []
while right < left:
    sum = nums[left] + nums[right]
    if sum > target:
        left -= 1
    elif sum < target:
        right += 1
    else:
        pair.append((nums[right], nums[left]))
        break
print("The target pairs", pair)

# Find unique pair with target sum
nums = [1, 2, 2, 3, 4, 4, 5, 6, 7, 8, 9]
target = 10

right = len(nums) - 1
left = 0
sum  = 0
pair  = []

while left < right:
    sum = nums[right] + nums[left]
    if sum > target:
        right -= 1
    elif sum < target:
        left += 1
    else:
        if ((nums[left], nums[right])) not in pair and ((nums[right], nums[left])):
            pair.append((nums[left], nums[right]))
        left += 1
        right -= 1
print("Unique pair with target sum = ", pair)