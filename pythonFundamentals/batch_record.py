# Q05. Batch a record stream
# Difficulty: Medium  |  Python 3
# Write a generator batches(iterable,size) that yields lists of at most size elements,
# without materializing the whole input. For range(7), size=3, expected [[0,1,2],[3,4,5],[6]]. Reject size <= 0.


def num_gen(num):
        yield num

b_range = 7
r = 0
size = 3
count = 7//3
lef = 7 - count*3 
total_batch = count+ lef
# print(total_batch)
# print(count)
# print(lef)
bactch = []
b_size = 0
size_range = 0
new_b = []
c= 0
for batch in range(total_batch):
    while b_size < size and r < b_range:
        
        new_b.append(next(num_gen(r)))
        b_size += 1
        r += 1
        c+= 1
    bactch.append(new_b)
    new_b = []
    r = c
    print(r)
    b_size = 0
print(bactch)
