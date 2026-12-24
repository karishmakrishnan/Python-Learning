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
# print(next(gen))

# Generator with for loop
def generate_numbers():
    yield 10
    yield 20
    yield 30


gen = generate_numbers()

for num in gen:
    print(num)  # call the next() internally

# generator with while loop
def generate_numbers():

    num = 1

    while num <= 5:
        yield num
        num += 1


for value in generate_numbers():
    print(value)

def generate_numbers():
    yield 10
    yield 20
    yield 30


gen = generate_numbers()

for num in gen:
    print(num)

print("Second loop")

for num in gen:
    print(num)


#  practical scenario
def customer_ids():

    for customer_id in range(1001, 1006):
        yield customer_id


for customer in customer_ids():
    print("Processing customer:", customer)