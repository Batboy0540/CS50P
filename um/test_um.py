from um import count


def test_single():
    assert count("um") == 1


def test_case_insensitive():
    assert count("Um") == 1
    assert count("UM") == 1


def test_with_punctuation():
    assert count("um?") == 1
    assert count("um...") == 1


def test_multiple():
    assert count("Um, thanks, um...") == 2


def test_not_substring():
    assert count("yummy") == 0
    assert count("album") == 0


def test_mixed():
    assert count("um um um") == 3