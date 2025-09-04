# Create an endless iterator using generator method to produce Prime numbers
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):  # Efficient check
        if num % i == 0:
            return False
    return True

def prime_generator(n):
    count = 0
    num = 2
    while count < n:
        if is_prime(num):
            yield num
            count += 1
        num += 1

# Example usage:
n = int(input("Enter how many prime numbers you want: "))
for prime in prime_generator(n):
    print(prime, end=" ")