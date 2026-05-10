def numbers(x: int) -> None:
    """
    :param x: number
    :return: chars of number in reverse order
    """
    if x < 10:
        print(x)
    else:
        print(x % 10)
        numbers(x // 10)