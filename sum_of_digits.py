# Adding the sum of digits.

def sum_of_digits(n):
    # Initialize a variable to hold the sum.
    total = 0

    # Convers number to string, loop over each digit, convert back to int, and add.
    for digits in str(n):
        total += int(digits)

    return total

# User input test.
number = int(input("Enter the number: "))
print(sum_of_digits(number))