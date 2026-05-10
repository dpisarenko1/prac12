def maxlist(a: list) -> int or None:
    """
    :param a: list of numbers
    :return: max number
    """
    if not a:
        return None

    if len(a) == 1:
        return a[0]
    return max(a[0], maxlist(a[1:]))