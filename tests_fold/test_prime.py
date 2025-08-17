from check_prime_no import is_prime

def test_is_prime():
    assert is_prime(8) == False
    assert is_prime(2) == True
    print('All tests passed!') 

test_is_prime()