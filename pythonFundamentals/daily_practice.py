# 01. Frequency counter
# Given a list of integers, return a dictionary containing the frequency of each value. Do not use collections.Counter.
# Input: [4, 2, 4, 3, 2, 4]  |  Output: {4: 3, 2: 2, 3: 1}
# Focus: Dictionaries, iteration, counting
Input = [4, 2, 4, 3, 2, 4]
frequency = {}

for n in Input:
    if n not in frequency:
        frequency[n] = 1
    else:
        frequency[n] += 1
print(frequency)

# Your approach / notes: __________________________________________________________
# ____________________________________________________________________________
# 02. Second-largest distinct value
# Return the second-largest distinct number in a list. If it does not exist, return None. Do not sort the list.
# Input: [10, 5, 8, 10, 7]  |  Output: 8
# Focus: Tracking variables, edge cases, one-pass algorithms
Input = [10, 5, 8, 10, 7]

max = 0
second = 0

for n in Input:
    if n > max:
        max = n
    if n < max and n > second:
        second = n
print("Second Largest: ", second)

# 03. First non-repeating character
# Given a string, return the first character that appears exactly once. Return None if every character repeats.
# Input: 'swiss'  |  Output: 'w'
# Focus: Strings, dictionaries, two-pass reasoning

str1 = "swiss"
char_frequency = {}

for s in str1:
    if s not in char_frequency:
        char_frequency[s] = 1
    else:
        char_frequency[s] += 1

for s in str1:
    if char_frequency[s] == 1:
        print(s)
        break
# 04. Move zeroes to the end
# Move all zeroes to the end of a list while preserving the relative order of non-zero values. Do this in-place if possible.
# Input: [0, 1, 0, 3, 12]  |  Output: [1, 3, 12, 0, 0]
# Focus: Two pointers, in-place updates

Input = [0, 1, 0, 3, 12,0,1,0,0]

def move_zero(data):
    left = 0
    right = 0
    while right < len(data)  :
        if data[left] == 0 and data[right] != 0:
            data[left], data[right] = data[right], data[left]
            left += 1
            right += 1
        else:
            right += 1
    return data

print(move_zero(Input))

# 05. Find the missing number
# A list contains n distinct numbers from the range 0 to n. Find the one missing number.
# Input: [3, 0, 1]  |  Output: 2
# Focus: Sets, arithmetic, XOR as an optional alternative

data = [3, 0, 1] 
def max_num(nums):
    max = 0
    for n in nums:
        if n > max:
            max = n
    return max

def missing_num(nums):
 n_distinct = [n for n in range(max_num(nums)+1)]
 print(nums)
 print(n_distinct)
 for n in n_distinct:
     if n not in nums:
        return n

print("The missing number in the given list: ", missing_num(data))

# 06. Group anagrams
# Given a list of words, group words that are anagrams of one another. The order of groups does not matter.
# Input: ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']  |  Output: groups equivalent to [['eat','tea','ate'], ['tan','nat'], ['bat']]
# Focus: Dictionary keys, sorting, tuples
# Your approach / notes: __________________________________________________________




# ____________________________________________________________________________
# 07. Longest consecutive sequence
# Given an unsorted list of integers, return the length of the longest run of consecutive values. Aim for O(n) time.
# Input: [100, 4, 200, 1, 3, 2]  |  Output: 4
# Focus: Sets, sequence boundaries, complexity








