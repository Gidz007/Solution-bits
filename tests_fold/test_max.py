from max_btn_no import max

# Testing the max logic.
def test_max():
    assert max(5, 10) == 10 # is greater.
    assert max(12, 9) == 12 # is greater.
    assert max(65, 89) == 89 # is greater.
    
    print('All tests passed!')

test_max()    