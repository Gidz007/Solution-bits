from cal_speed import speed

# A unite test of my speed function.
def test_speed():
    assert speed(100, 2) == 50
    assert speed(300, 4) == 75
    assert speed(0, 10) == 0
    print('All tests passed!')

test_speed()    