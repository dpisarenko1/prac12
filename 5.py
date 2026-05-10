def mod_number(a: int, b: int) -> int:
    """
    :param a: first number
    :param b: second number
    :return: the remainder of dividing a by b
    """
    if a < b:
        return a
    else:
        return mod_number(a-b, b)