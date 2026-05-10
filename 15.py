def ten_to_bin(x: int) -> str:
    """
    :param x: number in the decimal system
    :return: number in binary system
    """
    if x == 0:
        return '0'
    def to_bin(n: int) -> str:
        """
        :param n: num
        :return: number in binary system
        """
        if n == 0:
            return ""
        return to_bin(n // 2) + str(n % 2)

    return to_bin(x)
