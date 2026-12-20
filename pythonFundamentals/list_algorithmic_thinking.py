l1 = [1,2,3,4]
result = []
product = 1
for i in range(len(l1)):
    for j in range(len(l1)):
        if i == j:
            continue
        else:
            product = product*l1[j]
    result.append(product)
    product  = 1
print("input: ", l1)
print("Output: ", result)

# moving zero to the end
l1 = [0,1,0,3,12]

for i, num in enumerate(l1):
    if num  == 0:
        zero = l1.pop(i)
        l1.append(zero)
print(l1)