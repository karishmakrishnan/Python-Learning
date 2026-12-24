nums = [10, 20, 30, 40]

iterator = iter(nums)
print(iterator)

print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))


# generator
def count_numbers():

    num = 1

    while num <= 3:
        yield num
        num += 1


gen = count_numbers()

print(next(gen))
print(next(gen))
print(next(gen))

def generate_numbers():

    num = 2

    while num <= 8:
        yield num
        num += 2


gen = generate_numbers()

print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
