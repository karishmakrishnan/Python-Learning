# Determine whether two strings are anagrams. Ignore spaces and case; do not use sorted().
# Sample input / schema
# s1 = "listen"
# s2 = "silent"
# Expected result / success criteria
# True
def is_anagram(s1,s2):
    is_anag = True
    frequncy = {}
    if len(s1) != len(s2):
        is_anag = False
    elif len(s1) == len(s2):
        for s in s1:
            if s in s2 and s not in frequncy:
                frequncy[s] = 2
            if s not in s2 and s not in frequncy:
                frequncy[s]  = 1
    for val in frequncy.values():
        if val != 2:
            is_anag = False
            break
    return is_anag

s1 = "listen"
s2 = "silent"
print("The given strings are Anagram: ",is_anagram(s1,s2))

# optimised approachdef is_anagram(s1, s2):
def anagram(s1,s2):
    s1 = s1.lower().replace(" ", "")
    s2 = s2.lower().replace(" ", "")

    if len(s1) != len(s2):
        return False

    frequency = {}

    for char in s1:
        frequency[char] = frequency.get(char, 0) + 1

    for char in s2:
        if char not in frequency:
            return False

        frequency[char] -= 1

        if frequency[char] < 0:
            return False

    return True


s1 = "listen"
s2 = "silent"

print(is_anagram(s1, s2))

