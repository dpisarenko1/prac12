def comp(a: str, b: str, m: int, n: int) -> int:
    """
    :param a: first string
    :param b: second string
    :param m: length of first string
    :param n: length of second string
    :return: the general sequence of characters
    """
    if m == 0 or n == 0:
        return 0
    if a[m - 1] == b[n - 1]:
        return 1 + comp(a, b, m - 1, n - 1)
    else:
        return max(comp(a, b, m - 1, n), comp(a, b, m, n - 1))

"""
If one of the strings is empty (length is 0),
the common subsequence is empty, length is 0.
    
If the last characters of both strings match,
they are included in the common sequence,
and we add 1 to the length of the common sequence
for the remaining chars(excluding the last characters).

Otherwise, the overall sequence is a maximum of two
options: exclude the last character of the first line
or the last character of the second line.
"""