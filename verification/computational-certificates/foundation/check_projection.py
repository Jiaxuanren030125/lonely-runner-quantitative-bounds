"""Finite arithmetic checks for the reduced-denominator Fourier projection.

Run with Python 3.9 or later. No asymptotic claim is certified.
"""

from functools import cache
from math import gcd, lcm


@cache
def divisors(d):
    return tuple(i for i in range(1, d + 1) if d % i == 0)


@cache
def mobius(d):
    if d == 1:
        return 1
    return -sum(mobius(e) for e in divisors(d) if e != d)


def main():
    projections = pairs = multiples = 0
    for D in range(1, 97):
        def denominator(h):
            return D // gcd(D, h)

        for h in range(D):
            q = denominator(h)
            for d in divisors(D):
                symbol = sum(
                    mobius(d // e) for e in divisors(d) if h * e % D == 0
                )
                assert symbol == int(q == d)
                projections += 1
            for k in range(D):
                assert denominator(k * h) == q // gcd(q, k)
                assert lcm(q, denominator(k)) % denominator(h - k) == 0
                pairs += 1

    for N in range(3, 101):
        for s in range(1, 201):
            # The positive multiples through N cost at most u/N^2.
            # The rest cost at most 1/(s^2*u) for u>=1 by integration,
            # or at most 2/s^2 if u=0. Check the comparison to 3/(Ns).
            u = N // s
            if u:
                assert u * u * s * s + N * N <= 3 * N * s * u
            else:
                assert 2 * N <= 3 * s
            multiples += 1

    print(f"Projection symbols verified on {projections} inputs")
    print(f"Product and difference identities verified on {pairs} pairs")
    print(f"Arithmetic majorant verified on {multiples} inputs")


if __name__ == "__main__":
    main()
