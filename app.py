def add(a, b):
    """Повертає суму двох чисел."""
    return a + b


def subtract(a, b):
    """Повертає різницю двох чисел."""
    return a - b


def divide(a, b):
    """Ділення з перевіркою на нуль."""
    if b == 0:
        raise ValueError("Division by zero")
    return a / b


if __name__ == "__main__":
    print("2 + 3 =", add(2, 3))
    print("10 / 2 =", divide(10, 2))