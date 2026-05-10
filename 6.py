def degree5(n: int) -> int:
    """
    :param n: The power of the number is 5
    :return: what power of 5 is the natural number n.
    If n is not a power of five, the function should return the number -1.
    """
    if n == 1:
        return 0
    if n % 5 != 0:
        return -1
    result = degree5(n // 5)
    if result == -1:
        return -1
    else:
        return result + 1