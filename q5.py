# Create a generator to produce first n terms of Fibonacci series

def fibonacci(n):
    a,b=0,1
    while n:
        yield a
        a,b=b,a+b
        n=n-1
for item in fibonacci(n=int (input("Enter a number-:"))):
    print (item, end=" ")