def remainder(a: int, b: int) -> int:
    if b == 0:
        raise ZeroDivisionError("Деление на ноль")
    return a % b