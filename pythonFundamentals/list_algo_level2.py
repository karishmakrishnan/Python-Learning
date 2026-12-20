# longest consicutive sequence

nums = [100, 4, 200, 1, 3, 2]
sequence = []

for num in nums:
    if num-1 in nums or num+1 in nums:
        if num not in sequence:
            sequence.append(num)
print(f"Longest consicutive sequence: {sequence} and its length: {len(sequence)}")
# sub array sum equals k
nums   = [1,2,3,1,2,3,4,2, 1]
k = 3
sum  = nums[0]
count = 0
for i in range(1,len(nums)):
    sum += nums[i]
    if sum  == k:
        count += 1
    else:
        sum = nums[i]
print("The number of subarray equals:",k,"is:",count)

