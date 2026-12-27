# Q2. Longest Substring Without Repeating Characters
# Sliding Window | Medium
# Find the length of the longest substring containing no repeated characters.
# Sample input / schema
# s = "abcabcbb"
# Expected result / success criteria
# 3
s = "abcabcbbdbcfrg"
right = 0
left = 0
sub_str = ''

max_len = 0

while right < len(s):
    while s[right] in sub_str and left < right:
        # print(right)
        # left += 1
        sub_str = sub_str[1:]
        print(sub_str)
    if s[right] not in sub_str:
        sub_str += s[right]
        right += 1
        if len(sub_str) > max_len:
            max_len = len(sub_str)
    # print(sub_str)

print("The max length of sub string: ", max_len)
