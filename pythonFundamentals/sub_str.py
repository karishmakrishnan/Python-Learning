# Q04. Longest unique substring
# Difficulty: Hard  |  Python 3
# Given text="abcabcbb", return the length of the longest substring with no repeated characters. Expected: 3. Aim for O(n).

text = "abcdabcbb"

max_len = 0

sub_str = ''

for i in range(len(text)):
    if text[i] not in sub_str:
        sub_str += text[i]
        if len(sub_str) > max_len:
            max_len = len(sub_str)
    else:
        while text[i] in sub_str:
            sub_str = sub_str[1:]

print("The max length of sub_str: " ,sub_str, max_len)
    