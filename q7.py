# Create an endless iterator using generator method to produce terms of Fibonacci
# series

def fibonacci_endless():
    a,b=0,1

    while True:
        yield a
    
        a,b=b,a+b
t1=fibonacci_endless()
for _ in range(20):
    print (next(t1),end=" ")
   