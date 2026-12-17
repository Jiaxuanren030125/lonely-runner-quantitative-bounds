"""Arithmetic checks for the provisional translated progression addendum.

The expected independent rotation values are the midpoint integrals
in whole_table_stress.py. The calculation here uses coprime neighbours.
The measured interval for the limit follows from rational series tails.
No input files, random sampling or external libraries are used.
"""

from fractions import Fraction as F
from math import gcd


def rotation(n):
    return sum(
        F((n - 2 * q) ** 2 * (2 * r - n), n * n * q * r * (r - q))
        for q in range(1, (n + 1) // 2)
        for r in range(n - q, n)
        if gcd(q, r) == 1
    )


def bounds(J):
    numerator = sum(
        4 * (1 - F(1, 2 ** (k - 1))) / ((k - 1) ** 2 * k**2 * (k + 1))
        for k in range(2, J + 1)
    )
    denominator = sum(F(1, d * d) for d in range(1, J + 1))
    lower = numerator / (denominator + F(1, J))
    upper = (numerator + F(1, (J - 1) ** 4)) / (denominator + F(1, J + 1))
    return lower, upper


def main():
    expected = tuple(
        map(
            F,
            (
                "1/18", "1/12", "29/300", "14/135", "3/28", "53/480",
                "1907/17010", "892/7875", "8671/76230", "11513/99792",
                "135143/1171170", "255833/2207205", "785801/6756750",
                "672487/5765760", "6071497/52072020", "427087/3648645",
            ),
        )
    )
    actual = tuple(rotation(n) for n in range(3, 19))
    if actual != expected:
        raise AssertionError((actual, expected))
    low, high = bounds(200)
    if not F(118647, 10**6) < low < high < F(118650, 10**6):
        raise AssertionError((low, high))
    if not F(1, 48) - F(1, 8 * 1024) - F(3, 2 * 256) > F(1, 100):
        raise AssertionError("The lower bound at the stated cutoff failed")
    print("Coprime-gap formula agrees with all 16 midpoint integrals for n=N from 3 through 18")
    print("Series ratio lies strictly between 0.118647 and 0.118650")
    print("PASS for finite arithmetic only")


if __name__ == "__main__":
    main()
