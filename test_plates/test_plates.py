from plates import is_valid

def test_length():
    assert is_valid("AB")
    assert is_valid("ABC123")
    assert not is_valid("A")
    assert not is_valid("ABCDEFG")

def test_start_letters():
    assert not is_valid("1A")
    assert not is_valid("A1")
    assert is_valid("AB")

def test_alphanumeric():
    assert not is_valid("AB!")
    assert not is_valid("AB ")
    assert is_valid("AB12")

def test_numbers():
    assert not is_valid("AB012")
    assert is_valid("AB12")
    assert is_valid("AB1")

def test_trailing_letters():
    assert not is_valid("AB12C")
    assert is_valid("AB123")

def test_mixed_cases():
    assert is_valid("CS50")
    assert not is_valid("C50S")    