from check_even_odd_no import is_even

# Testing is_even Logic.
def test_is_even():
    assert is_even(7) == False  # is odd
    assert is_even(8) == True   # iS even
    print('Fucntion passes all test!')

test_is_even()    