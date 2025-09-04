# Create a generator to produce first n odd natural numbers
def odd_number(n):
    a=1
    while n:
        yield a
        a=a+2
        n-=1
for e in (odd_number(n=int (input("Enter a number-:")))):
    print (e)

