def nod(a: int, b: int) -> int:
    """
    :param a: first number
    :param b: second number
    :return: the greatest common divisor
    """
    if b == 0:
        return a
    else:
        return nod(b, a % b)