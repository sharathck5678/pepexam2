def Fibonacci(n):
    a=0
    b=1
    for i in range(n):
        yield a
        a, b = b,a+b

for num in Fibonacci(10):
    print(num)

fib = Fibonacci(10)
print('\n')
print(next(fib))
print(next(fib))
print(next(fib))
print(next(fib))