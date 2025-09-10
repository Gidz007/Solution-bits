from factorial_of_no import factorial

# Testing the factorial of a number.
def test_factorial():
    assert factorial(5) == 120
    assert factorial(3) == 6
    assert factorial(7) == 5040

    print('All tests passed!')

test_factorial()    