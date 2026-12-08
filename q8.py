count = 0

def fib(n):
    global count
    count = count + 1

    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib(n - 1) + fib(n - 2)


numbers = []

for i in range(8):
    numbers.append(fib(i))

print(numbers)

count = 0
result = fib(4)

print("fib(4) =", result, "using", count, "calls")