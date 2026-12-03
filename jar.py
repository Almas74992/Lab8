class Jar:
    def __init__(self, capacity=12):
        if not _is_int(capacity) or capacity < 0:
            raise ValueError("Capacity must be a non-negative int")
        self._capacity = capacity
        self._size = 0

    def __str__(self):
        return "🍪" * self._size

    def deposit(self, n):
        _check_amount(n)
        if self._size + n > self._capacity:
            raise ValueError("Too many cookies")
        self._size += n

    def withdraw(self, n):
        _check_amount(n)
        if n > self._size:
            raise ValueError("Not enough cookies")
        self._size -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size


def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def _check_amount(n):
    if not _is_int(n) or n < 0:
        raise ValueError("Amount must be a non-negative int")
