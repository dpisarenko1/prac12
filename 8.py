def fib(k: int) -> int:
    """
    :param k: number of char
    :return: k-numbered char of fibonacci
    """
    if k == 1:
        return 0
    elif k == 2:
        return 1
    else:
        return fib(k - 1) + fib(k - 2)