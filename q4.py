# Create a generator to produce squares of first N natural numbers

def Square_natural(n):
    a=1
    while n:
        yield a**2
        a=a+1
        n=n-1
for item in Square_natural(n=int (input("Enter a number-:"))):
    print (item, end=" ")