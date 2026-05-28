from jar import Jar
import pytest

def test_init():
    jar = jar(10)
    assert jar.capacity == 10
    assert jar.size == 0

    with pytest.raises(ValueError):
        jar(-1)

def test_str():
    jar = jar()
    jar.deposit(3)
    assert str(jar) == "🍪🍪🍪"

def test_deposit():
    jar = Jar(5)
    jar.deposit(3)
    assert jar.size == 2

    with pytest.raises(ValueError):
        jar.withdraw(5)

def test_edge_cases():
    jar = Jar(5)

    with pytest.raises(ValueError):
        jar.deposit(-1)

        with pytest.raises(ValueError):
            jar.withdraw(-1)