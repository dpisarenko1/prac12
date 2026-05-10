def combin(n: int, k: int) -> int:
    """
    :param n: number of items
    :param k: number of selected items
    :return: a combination of n to k
    """
    if k == 0 or k == n:
        return 1
    if k > n:
        return 0
    return combin(n - 1, k - 1) + combin(n - 1, k)