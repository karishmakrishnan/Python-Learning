l1 = [1,2,3,4]
result = []
product = 1
for i in range(len(l1)):
    for j in range(len(l1)):
        if i == j:
            continue
        else:
            product = product*l1[j]
    result.append(product)
    product  = 1
print("input: ", l1)
print("Output: ", result)

# moving zero to the end
l1 = [0,1,0,3,12]

for i, num in enumerate(l1):
    if num  == 0:
        zero = l1.pop(i)
        l1.append(zero)
print(l1)

# maximum subarray sum in list
nums  = [4,-6,3,5,-2]
sub_array = [nums[0]]
current_sum  = nums[0]
max_sum  = nums[0]
for i in range(1,len(nums)):
    current_sum  += nums[i]
    sub_array.append(nums[i])
    if current_sum > max_sum:
        max_sum = current_sum
        sub_array.append(nums[i])
        print(sub_array)
    elif current_sum < max_sum:
        current_sum = nums[i]
        # sub_array.pop(i-1)
        sub_array = []
        # sub_array.append(nums[i])
    print("sb",sub_array)
print(max_sum)
print(sub_array)