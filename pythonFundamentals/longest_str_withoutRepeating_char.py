# Q2. Longest Substring Without Repeating Characters
# Sliding Window | Medium
# Find the length of the longest substring containing no repeated characters.
# Sample input / schema
# s = "abcabcbb"
# Expected result / success criteria
# 3
s = "abcabcbb"
left = 0 
right = 0

sub_str = ''

max_len = 0

while right < len(s):
    if s[right] not in sub_str:
        sub_str += s[right]
        right += 1
    elif s[right] in sub_str:
        if len(sub_str) > max_len:
            max_len = len(sub_str)
        sub_str = ""
        sub_str += s[right]
        left = right
        right += 1
print("The max length of sub string: ", max_len)