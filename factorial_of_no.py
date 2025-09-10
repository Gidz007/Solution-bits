# Fuctorial of a number.

def factorial(n):
    # Factorial : n! = n x (n-1) x (n-2) ... x 1.

    result = 1
    for i in range(1, n+1):
        result *= i
    return result 


# User input.
input1 = int(input('Enter the fac number: '))
print(factorial(input1))   