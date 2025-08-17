# Checking if a number is a prime number.

def is_prime(n):    # A function takes in a parameter.
    # Prime numbers a greater than 1.
    if n <= 1:
        return False

    # Check divisibility from 2 up to n-1 using range.
    for i in range(2, n):
        if n % i == 0:  # If divisible by i, not prime.
            return False

    # If no divisors found it is prime.
    return True    

# Manual test.
print(is_prime(20))  


   