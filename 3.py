def progress(a1: float, r: float, n: int) -> float:
    """
    :param a1: first number
    :param r: the difference in progression
    :param n: number of last character
    :return:  last char of progression
    """
    if n == 1:
        return a1
    else:
        return progress(a1, r, n - 1) + r
