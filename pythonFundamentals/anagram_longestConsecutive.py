# 06. Group anagrams 

# Given a list of words, group words that are anagrams of one another. The order of groups does not matter. 

# Input: ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']  |  Output: groups equivalent to [['eat','tea','ate'], ['tan','nat'], ['bat']] 

# Focus: Dictionary keys, sorting, tuples 

# Your approach / notes: __________________________________________________________ 

Input = ['eat', 'tea', 'tan', 'ate', 'nat', 'bat'] 

anagram_dict = {}

for s in Input:
    sort_s = ''.join(sorted(s))
    if sort_s not in anagram_dict:
        anagram_dict[sort_s] = []
    anagram_dict[sort_s].append(s)
# for s in Input:
#     s_sort = "".join(sorted(s))
#     anagram_dict[s_sort].append(s)
# print(anagram_dict)

anagram_list = [n for n in anagram_dict.values()]
print(anagram_list)





# 07. Longest consecutive sequence 

# Given an unsorted list of integers, return the length of the longest run of consecutive values. Aim for O(n) time. 

# Input: [100, 4, 200, 1, 3, 2]  |  Output: 4 

# Focus: Sets, sequence boundaries, complexity 