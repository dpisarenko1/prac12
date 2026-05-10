def ten_to_n(x: int, n: int) -> str:
    """
    :param x: number in the decimal system
    :param n: new system
    :return: number in n system
    """
    digits = "0123456789ABCDEF"
    def to_n(num: int) -> str:
        """
        :param num: the system
        :return: number in n system
        """
        if num < n:
            return digits[num]
        return to_n(num // n) + digits[num % n]

    return to_n(x)

