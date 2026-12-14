"""Finite checks for A logarithmic bound and a limit law for local lonely runner spectra.

Run with Python 3 and the standard library. For the stated finite sample,
compare the signed-inverse interval test of Section 6 with an independent
enumeration of all right endpoints of open forbidden arcs. Both use exact
integer comparisons. Check the prime divisibility in Section 4 on the
nonstandard candidates. No conclusion for untested parameters follows.
"""

from fractions import Fraction
from itertools import product
from math import gcd


SAMPLE_SIZES = (27, 31, 32, 34, 35, 37, 38, 40, 42, 44, 48, 52)
CUTOFFS = (6, 8)
EXPECTED = (1968, 37714, 5)


def direct(speeds, N, d):
    """Test M >= 1/(N-d) by direct arc endpoints, with no inverse sieve."""
    a = d.denominator
    b = N * a - d.numerator
    # The required radius is a/b. Reflection restricts the search to
    # [0,1/2]. Time zero is blocked, so the first passing time must
    # be a right endpoint (k*b+a)/(v*b) of an open forbidden arc.
    for v in speeds:
        den = v * b
        lo = a * v
        hi = den - lo
        for k in range((v + 1) // 2):
            num = k * b + a
            if all(lo <= (w * num) % den <= hi for w in speeds):
                return True
    return False


def has_uncovered_point(start, intervals):
    """Return whether [start, 1] escapes the union of open intervals.

    Each triple (s,t,r) gives the interval (s/r,t/r), r positive.
    Jump to the farthest right endpoint covering the current point.
    Equality at an endpoint is admissible.
    """
    u, v = start
    while u <= v:
        best = None
        for s, t, r in intervals:
            if s * v < u * r < t * v:
                if best is None or t * best[1] > r * best[0]:
                    best = (t, r)
        if best is None:
            return True
        u, v = best
    return False


def inverse_test(speeds, N, d, H, multipliers):
    """Test the signed representatives and interval endpoints in Section 6."""
    a = d.denominator
    b = N * a - d.numerator
    for h, j in enumerate(multipliers, 1):
        if j == 1:
            continue
        q = N - h
        for z in range(-H, H + 1):
            if z == 0 or gcd(z, q) != 1:
                continue
            spans = []
            # Negative ell cannot block since sigma > 0 and q/(N-d) <= 1.
            for ell in range(H + 3):
                for w in range(-H - 2, H + 3):
                    v = w * q + ell * z
                    if v in speeds:
                        spans.append(((ell * b - a * q) * N,
                                      (ell * b + a * q) * N, b * v))
            if has_uncovered_point((1, j), spans):
                return True
    return False


def check_prime_interval(N, multipliers, d):
    # The upper endpoint is at most H <= 8 on this sample.
    for h, j in enumerate(multipliers, 1):
        if h < 2 or j == 1:
            continue
        for p in (2, 3, 5, 7):
            if h < p < j * (h - d) and multipliers[0] * (N - h) % p:
                raise ArithmeticError(("prime interval", N, multipliers, h, p, d))


def check():
    cases = tests = nonstandard = 0
    for H in CUTOFFS:
        levels = sorted({Fraction(a, b) for b in range(1, H + 1)
                         for a in range(1, b + 1)})
        choices = [range(1, H // h + 1) for h in range(1, H // 2 + 1)]
        for N in SAMPLE_SIZES:
            for js in product(*choices):
                speeds = {j * (N - h) for h, j in enumerate(js, 1)}
                speeds.update(range(1, N - len(js)))
                if len(speeds) != N - 1:
                    raise ArithmeticError(("duplicate speed", N, H, js))
                cases += 1
                top = Fraction(0)
                # Higher levels impose stronger requirements. Stop at
                # the first jointly failed test or at the cutoff d=1.
                for d in levels:
                    tests += 1
                    exact = direct(speeds, N, d)
                    model = inverse_test(speeds, N, d, H, js)
                    if exact != model:
                        raise ArithmeticError(("threshold", N, H, js, d, exact, model))
                    if not exact:
                        break
                    top = d
                if top != 1 and (1 - top).numerator > 1:
                    nonstandard += 1
                    check_prime_interval(N, js, top)
    counts = (cases, tests, nonstandard)
    if counts != EXPECTED:
        raise ArithmeticError(("unexpected sample counts", counts, EXPECTED))
    print("Pattern instances:", cases)
    print("Exact threshold comparisons:", tests)
    print("Nonstandard instances checked for prime divisibility:", nonstandard)
    print("All finite checks passed.")


if __name__ == "__main__":
    check()
