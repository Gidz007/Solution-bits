from reverse import reverse_string

# Testing the reverse Logic.

def test_reverse_string():
    assert reverse_string('hello') == 'olleh'
    assert reverse_string('you') == 'uoy'
    assert reverse_string('trust') == 'tsurt'

    print('All tests passed!')


test_reverse_string()  