def function1(x: int) -> int:
    """
    :param x: number
    :return: 1 if common 0 if not
    """
    if x <= 1:
        return 0
    if x == 2:
        return 1
    def if_common(n: int, d: int) -> int:
        """
        :param n: number
        :param d: del
        :return: 1 if common, 0 if not
        """
        if d * d > n:
            return 1
        if n % d == 0:
            return 0
        return if_common(n, d + 1)

    return if_common(x, 2)