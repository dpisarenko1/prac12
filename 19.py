def count(a: int, b: int) -> int:
    """
    :param a: length of first sight
    :param b: length of second sight
    :return: count of squares from rectangle
    """
    if a == 0 or b == 0:
        return 0
    if a == b:
        return 1
    if a > b:
        return (a // b) + count(b, a % b)
    else:
        return (b // a) + count(a, b % a)