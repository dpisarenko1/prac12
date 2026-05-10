def sum_progress(a1: float, r: float, n: int) -> float:
    """
    :param a1: first char of progress
    :param r: the difference of progress
    :param n: number of last char
    :return: sum of progress
    """
    if n == 1:
        return a1
    else:
        return sum_progress(a1, r, n - 1) + (a1 + (n-1) * r)
