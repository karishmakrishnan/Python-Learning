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
        if ((nums[left], nums[right])) not in pair and ((nums[right], nums[left])) not in pair:
            pair.append((nums[left], nums[right]))
        left += 1
        right -= 1
print("Unique pair with target sum = ", pair)

# moving zero's using 2 pointer
nums = [0, 4, 0, 2, 0, 7, 3, 0, 9]
left = 0
right = 0

while right < len(nums):
    
    if nums[right] !=  0:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
    right += 1
print("The list after moving zero:", nums)

# remove duplicate using one direction 2 pointer
# nums = [1, 1, 2, 2, 2, 3, 4, 4, 5, 5]
# nums = [1,2,3,4,5]
nums = [1, 1, 2, 2, 3, 4, 4, 5, 5]
left = 0
right = 0

while right < len(nums):
    if nums[left] != nums[right]:
        left += 1
        nums[left] = nums[right]
        
    right += 1
# print(left)
# nums = nums[:left+1]
del nums[left+1: ]
print(nums)
    