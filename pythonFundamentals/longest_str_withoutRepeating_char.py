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

# optimized solutiondef longest_substring(s):
def longest_substring(s):
    left = 0
    max_len = 0
    seen = set()

    for right in range(len(s)):

        while s[right] in seen:
            seen.remove(s[left])
            left += 1

        seen.add(s[right])

        max_len = max(max_len, right - left + 1)

    return max_len


s = "abcabcbb"

print(longest_substring(s))
