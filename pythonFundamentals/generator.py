# Q12. Retry backoff sequence
# Difficulty: Medium  |  Python 3
# Write a generator that yields delays for
# attempts 1..n using min(base*2**(attempt-1),cap). 
# base=2, cap=10, n=5 -> [2,4,8,10,10]. 
# Validate nonnegative n and positive base/cap.

def sequence(base, cap, attempt):
    if base > 0 and cap > 0:
        yield min(base*2**(attempt -1), cap)


base=2
cap=10
n=5
result = []
def backoff(n):
    if n > 0:
        for i in range(1,n+1):
            val = next(sequence(base,cap,i))
            result.append(val)
    print(result)

backoff(n)
