# 07. Longest consecutive sequence 

# Given an unsorted list of integers, return the length of the longest run of consecutive values. Aim for O(n) time. 

# Input: [100, 4, 200, 1, 3, 2]  |  Output: 4 

# Focus: Sets, sequence boundaries, complexity 

consicutive = set()
nums =  [100, 4, 200, 1, 3, 2]

for num in nums:
    if num+1 in nums or num-1 in nums:
        consicutive.add(num)
print(len(consicutive))

num_set = set(nums)
print(num_set)

start = 0
count = 0


    