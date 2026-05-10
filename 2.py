def count(n: int) -> int:
    """
    :param n: number
    :return: count of symbols in n
    """
    if n < 10:
        return 1
    else:
        return 1 + count(n // 10)
