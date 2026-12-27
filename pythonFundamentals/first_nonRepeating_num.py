# Q3. First Non-Repeating Number
# Hash Map | Medium
# Return the first integer appearing exactly once in the input order. Return None if all repeat.
# Sample input / schema
# nums = [4, 5, 4, 6, 5, 7, 8, 7]
# Expected result / success criteria
# 6
# # 
nums = [4, 5, 4, 6, 5, 7, 8, 7]

def non_repeating_num(nums):
    seen = set()
    duplicate = []
    result = 0
    for num in nums:
        if num in seen:
            duplicate.append(num)
        seen.add(num)
    if duplicate:
        for num in nums:
            if num not in duplicate:
                result   = num
                break
    else:
        result = nums[0]

    if result != 0:
        return result
    else:
        return None


result = non_repeating_num(nums)
print(result)

# optimized solution using dictionarydef non_repeating_num(nums):
def nonrepeat(nums):
    freq = {}

    for num in nums:
        freq[num] = freq.get(num, 0) + 1

    for num in nums:
        if freq[num] == 1:
            return num

    return None


nums = [4, 5, 4, 6, 5, 7, 8, 7]

print(non_repeating_num(nums))


