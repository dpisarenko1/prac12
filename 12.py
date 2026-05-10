def search(a: list, x: int) -> int:
    """
    :param a: list of numbers
    :param x: searching number
    :return: 1 or 0
    """
    if not a:
        return 0

    if a[0] == x:
        return 1

    return search(a[1:], x)