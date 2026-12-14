"""Finite arithmetic checks for the predecessor case in single.md.

No floating-point arithmetic. The two loops check a short prime-interval
claim up to 10^6 and a finite list of normalized cyclic sums.
"""
from bisect import bisect_right
from fractions import Fraction as F
from math import isqrt


def primes(n):
    marks = bytearray([1]) * (n+1)
    marks[:2] = b"\x00\x00"
    for p in range(2, isqrt(n)+1):
        if marks[p]:
            marks[p*p::p] = bytes((n-p*p)//p+1)
    return [p for p in range(2, n+1) if marks[p]]


def cyclic_test(r, digits, bound):
    """Check every right-hand limit as a scaled digit is crossed."""
    den = 1
    while den < max(digits):
        den *= r
    points = []
    for w in digits:
        while w < den:
            w *= r
        assert den <= w < den*r
        points.append(w)
    points.sort()
    assert len(set(points)) == len(points)
    twice = points + [r*x for x in points]
    for i, x in enumerate(points):
        # Discard digits at 2*x exactly since their contribution is zero.
        # First use only the first six digits and the largest denominator.
        if i+6 < len(twice) and 100*twice[i+6] <= 169*x:
            continue
        total = F(0)
        for j in range(i+1, len(twice)):
            y = twice[j]
            if y >= 2*x:
                break
            total += F(2*x-y, 2*y)
            if total >= bound:
                break
        if total < bound:
            return False
    return True


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    ps = primes(1_300_000)
    # For real x >= 120 the sixth prime > x is locally constant
    # until x reaches the next prime. Check the starts of all pieces.
    cases = 0
    for x in [120] + [p for p in ps if 120 < p < 10**6]:
        sixth = ps[bisect_right(ps, x)+5]
        assert 10*sixth < 13*x
        cases += 1
    print(f"six primes in (x,1.3x), 120 <= x < 10^6: {cases} pieces")

    failures = []
    total = 0
    for r in [2, 3, 5, 7, 11]:
        product = 1
        for p in ps:
            if p == r:
                break
            product *= p
        count = 0
        for d in range(2, (120*r-1)//(product+1)+1):
            for j in range(max(r, product+1), (120*r-1)//d+1):
                t = d*j
                a = max(d, r+1, 1+(j-1)//product)
                digits = [1] + ps[bisect_right(ps, a-1):bisect_right(ps, t-1)]
                bound = min(F(1, 2), F(d*d//4, d*j*(j+1)))
                if not cyclic_test(r, digits, bound):
                    failures.append((r, d, j))
                    assert (r, d, j) == (2, 14, 2)
                    assert cyclic_test(r, digits+[3], bound)
                count += 1
        print(f"r={r:2d}, P={product:3d}: {count} triples")
        total += count
    assert failures == [(2, 14, 2)]
    print(f"PASS: {total} triples, digit 3 added only at {failures[0]}")


if __name__ == "__main__":
    main()
