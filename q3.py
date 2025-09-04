# Create a generator to produce first n even natural numbers

def even_number(n):
    a=2
    while n:
        yield a
        a=a+2
        n=n-1
for e in even_number(n=int(input("Enter a number-:"))):
    print(e,end=" ")