"""Exact four-row supply calculations, including two distinct decimal witnesses."""

from fractions import Fraction as F
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("Verification needs assertions. Omit -O and -OO.")


def counts(K, L):
    """Compare inclusion-exclusion with the first two moments of the tail."""
    assert K >= L >= 1
    s = K+L
    rank = lower = 0
    for mask in product((0, 1), repeat=4):
        sign = (-1)**sum(mask)
        j = s-sum((a+1)*x for a, x in zip((K, K, L, L), mask))
        if j >= 0:
            rank += sign*comb(j+3, 3)
            lower += sign*comb(j+3, 4)
    primary = s*rank-lower
    D0 = (L+1)**2
    D1, r1 = divmod(L*(L+1)*(L+2), 3)
    D2, r2 = divmod(L*(L+1)**2*(L+2), 6)
    assert r1 == r2 == 0
    assert rank == (K+1)*D0-D1
    assert 2*primary == (2*s+1)*rank-(K+1)**2*D0
    auxiliary, rem = divmod(K*(K+1)*D0-(2*K+1)*D1+D2, 2)
    assert rem == 0

    # Independent expansion of the sum over positive and negative displacements.
    total = (L+1)*comb(K+1, 2)
    first = L*(L+1)//2
    second = L*(L+1)*(2*L+1)//6
    third = first**2
    total += ((L+1)*K*(K+1)*L-((L+1)*(2*K+1)+K*(K+1))*first
              +(L+2*K+2)*second-third)
    assert total == auxiliary
    return rank, primary, auxiliary


def small():
    n = 0
    for K in range(1, 36):
        for L in range(1, K+1):
            rank, primary, auxiliary = counts(K, L)
            # For each tail, enumerate the first coordinate. The second is forced.
            hist = [0]*(K+L+1)
            extra = 0
            for a, b in product(range(L+1), repeat=2):
                width = sum(0 <= K+L-a-b-i <= K for i in range(K+1))
                extra += comb(width, 2)
                for s in range(a+b, K+L+1):
                    z = s-a-b
                    hist[s] += min(z, 2*K-z, K)+1
            assert rank == hist[K+L]
            assert primary == sum(rank-x for x in hist[:-1])
            assert auxiliary == extra
            n += 1
    assert n == 630
    print("Direct four-row counts", n)


def margins():
    # K, L, Q' at the origin, epsilon, layers divided by R, expected constant.
    choices = (
        (40, 20, "2.896", ".02", 500, F(13657, 5)),
        (1000, 600, "2.86", ".0005", 20000, F(6487194, 5)),
        (25000, 14750, "2.859", ".00004", 250000, F(50817379962789, 100)),
        (50000, 30000, "2.859", ".00001", 10**6, F(45575704859524, 5)),
        (850000, 500000, "2.85895", ".000001", 10**7, F(15751789389250604803, 40)),
        (10**9, 589454000, "2.85894542", "1e-9", 10**10, F(396129592503088075923283686775029, 10**6)),
        (10**9, 589450000, "2.85894542", "1e-10", 10**11, None),
    )
    for K, L, power, loss, layers, target in choices:
        R, T, B = counts(K, L)
        sr = (K+L)*R
        q, eps = F(power), F(loss)
        assert 1-eps-2*(3-q) > 0
        assert F(4*R+1, layers*R) < eps/2
        gap = q*T+(1-eps)*B-2*sr
        slopes = (2*sr-4*B, sr-T-F(B, 2), sr-F(B, 2), T)
        assert min(gap, *slopes) > 0
        if target is None:
            assert gap/T == F(338527418812590567060663, 183236325051830087190520000000000)
        else:
            assert gap == target
        if (K, L) == (1000, 600):
            assert (R, T, B) == (289201801, 281905600900, 119256670400)
            origin = gap-F(".004")*T
            restricted = origin+F(".003")*slopes[0]
            assert origin == -F(5631624824, 5) and restricted == 218932280
            print("At 2.856 the four-row constant is negative, then positive at lambda=.003",
                  origin, restricted)
        if power == "2.85894542":
            assert gap-F(".00000001")*T < 0
            print("K, L, loss and margin at 2.85894542", K, L, eps, gap)
    print("Positive historical comparisons", len(choices))


if __name__ == "__main__":
    small()
    margins()
