def pownum(a: float, n: int) -> float:
    """
    Recursive calculation of a number's power
    :param a: a real number
    :param n: degree indicator
    :return: the result is a^n
    """
    if n == 0:
        return 1
    elif n == 1:
        return a
    else:
        return a * pownum(a, n-1)



