import pytest

from jar import Jar


def test_init():
    assert Jar().capacity == 12
    assert Jar().size == 0
    assert Jar(5).capacity == 5
    assert Jar(0).capacity == 0
    for bad in [-1, 2.5, "12", None, True]:
        with pytest.raises(ValueError):
            Jar(bad)


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪" * 12
    jar.withdraw(5)
    assert str(jar) == "🍪" * 7


def test_deposit():
    jar = Jar(10)
    jar.deposit(4)
    assert jar.size == 4
    jar.deposit(6)
    assert jar.size == 10
    with pytest.raises(ValueError):
        jar.deposit(1)
    assert jar.size == 10
    for bad in [-1, 1.5, "2", None, True]:
        with pytest.raises(ValueError):
            jar.deposit(bad)


def test_withdraw():
    jar = Jar(10)
    jar.deposit(7)
    jar.withdraw(3)
    assert jar.size == 4
    jar.withdraw(4)
    assert jar.size == 0
    with pytest.raises(ValueError):
        jar.withdraw(1)
    jar.deposit(2)
    for bad in [-1, 3, 1.5, "1", None, True]:
        with pytest.raises(ValueError):
            jar.withdraw(bad)
    assert jar.size == 2
