def simmetr(s: str, i: int, j: int) -> bool:
    """
    :param s: start string
    :param i: start number
    :param j: end number
    :return: True if symmetrical, False otherwise
    """
    left = i - 1
    right = j - 1

    def checking(l: int, r: int) -> bool:
        """
        :param l: left index
        :param r: right index
        :return: True if symmetrical, False otherwise
        """
        if l >= r:
            return True
        if s[l] != s[r]:
            return False
        return checking(l + 1, r - 1)

    return checking(left, right)