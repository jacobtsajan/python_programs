def fib(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

try:
    n = int(input("Enter limit: "))
    if n < 0:
        print("Please enter a non-negative integer.")
    else:
        print(f"Fibonacci number at position {n} is {fib(n)}")
except ValueError:
    print("Invalid input. Please enter an integer.")
