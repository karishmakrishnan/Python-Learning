# Recursion | Medium
# Recursively flatten a nested list of integers without external libraries.
# Sample input / schema
# data = [1, [2, 3], [4, [5, 6]], 7]
# Expected result / success criteria
# [1, 2, 3, 4, 5, 6, 7]


def flattern_list(l1):
    flattern = []
    for num in l1:
        if isinstance(num, list):
                # nested_list = flattern_list(num)
                # for n in nested_list:
                #      flattern.append(n)
                flattern.extend(flattern_list(num))
        else:
            flattern.append(num)
    return flattern

data = [1, [2, 3], [4, [5, 6]], 7]
data = [1, [], [2, [3, []]], 4]
result = flattern_list(data)
print(result)