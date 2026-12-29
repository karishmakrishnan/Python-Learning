# Q11. Find missing integer ranges
# Difficulty: Hard  |  Python 3
# Given sorted unique IDs [1001,1002,1005,1006,1010], 
# return inclusive missing ranges [(1003,1004),(1007,1009)]. Empty/single-element input -> []. Aim for O(n).

def gen_val(num):
    yield num+1

def missing_range(data):
    left = 0
    count = 0
    diff = 0
    missing_id = []
    if not data or len(data) == 1:
        return []
    else:
     for i in range(1,len(data)):
        diff = data[i] - data[left]
        if diff > 1:
            value = data[left]+1
            while count != diff:
                missing_id.append(value)
                print(value)
                value += 1
                count += 1
        left += 1
    return missing_id

id = [1001,1002,1005,1006,1010]
print(f"missing range of {id}: ", missing_range(id))

# corrected solution def missing_range(data):
def missing_range2(data):
    left = 0
    missing_id = []

    if not data or len(data) == 1:
        return []

    for i in range(1, len(data)):

        diff = data[i] - data[left]

        if diff > 1:
            start = data[left] + 1
            end = data[i] - 1

            missing_id.append((start, end))

        left += 1

    return missing_id


ids = [1001, 1002, 1005, 1006, 1010]

print(missing_range(ids))