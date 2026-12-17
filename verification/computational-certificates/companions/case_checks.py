"""Check the finite arithmetic in the multi-agent case study with Python 3.10+.

Run python -B -X utf8 case_checks.py with assertions enabled.
Only the standard library is used. No inputs or files are needed.
The computations check arithmetic, not the underlying asymptotic arguments.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, gcd, prod


def parameter_margins(row, old_expression=False):
    D, q, d3, d4, cut = map(Q, row.split())
    x = 3 - D
    assert 0 < x < Q(1, 8)
    t = 2*x/3
    loss = t*t/(9-6*x) if old_expression else t*t/(2*(1-t))
    assert loss == (Q(2, 9) if old_expression else 1) * 2*x*x/(9-6*x)
    psi = Q(627, 1000)*x + loss
    for k, d, lo, hi in ((3, d3, 0, cut), (4, d4, cut, 1)):
        K, H, M, r = 2*k-1, k*(k+1), 2-d, 2*q

        def f(v):
            lam = M-v
            return (H*(1-lam-d*d/2) + K*lam*lam - M**3 +
                    6*v*(lam-1) - K*psi*lam*(3*M-2*lam) - M*r*(K-r))

        # Reconstruct the Bernstein coefficients of degree 2 on [lo, hi].
        # Adjacent differences determine the signs of the endpoint derivatives.
        f0, f1 = f(lo), f(hi)
        mid = 2*f((lo+hi)/2) - (f0+f1)/2
        if k == 3:
            assert f0 > mid > f1
        else:
            assert f0 < mid < f1
        assert min(f0, f1) == f(cut)
        yield f(cut)


def parameters():
    initial = (
        '2.99993 .02515 .40 .37 .230',
        '2.999   .02460 .40 .37 .230',
        '2.995   .02230 .41 .37 .230',
        '2.990   .01950 .41 .37 .230',
        '2.980   .01390 .41 .38 .231',
        '2.970   .00830 .42 .38 .232',
        '2.960   .00270 .42 .39 .233',
        '2.956   .00050 .42 .39 .233',
    )
    revised = initial[:4] + (
        '2.980   .01380 .41 .38 .231',
        '2.970   .00810 .42 .38 .232',
        '2.960   .00250 .42 .39 .233',
        '2.956   .00020 .43 .39 .234',
    )
    results = []
    for label, rows, wrong in (
        ('initial expression and parameters', initial, True),
        ('upstream expression and initial parameters', initial, False),
        ('upstream expression and corrected parameters', revised, False),
    ):
        margins = [tuple(parameter_margins(row, wrong)) for row in rows]
        results.append(margins)
        print(label)
        for row, values in zip(rows, margins):
            print(row.split()[0], *values)
    assert all(min(pair) > 0 for pair in results[0])
    assert [k for k, pair in enumerate(results[1]) if max(pair) < 0] == [4, 5, 6, 7]
    assert results[1][4] == (Q(-1728129, 9250000000), Q(-741410717, 925000000000))
    assert results[2][4] == (Q(128164119, 92500000000), Q(1339885903, 925000000000))
    assert min(map(min, results[2])) == Q(5795587505359, 44997900000000000)


def determinant():
    cap = (16, 16, 8, 8, 8)
    levels = Counter()
    blocks = Counter()
    for e in product(*(range(m+1) for m in cap)):
        levels[sum(e)] += 1
        if sum(e) == 28:
            blocks[e[2:]] += 1
    assert sum(levels.values()) == 210681
    assert len(blocks) == 729
    assert all(k == 17-abs(sum(t)-12) for t, k in blocks.items())
    R = levels[28]
    T = sum(j*(levels[j]-levels[j-1]) for j in range(29))
    B = sum(comb(x, 2) for x in blocks.values())
    assert T == 28*R - (17**2*9**3-R)//2
    assert (R, T, B) == (9753, 172620, 62874)
    assert Q('2.856')*T+Q('.99')*B-56*R == Q(453999, 50)
    print('five rows', R, T, B)
    # A minimal example illustrating separate filters.
    q = 5
    b = [q*2, q*3]
    assert [[i for i, z in enumerate(b) if gcd(D, z) == 1] for D in (2, 3)] == [[1], [0]]
    assert all(gcd(D, prod(b)) > 1 for D in (2, 3))


def derivative():
    # G(X,Y) = (3X-2Y)(X+Y). At (2,3) its gradient is 5(3,-2).
    a, b = 2, 3
    assert (6*a+b, a-4*b) == (5*b, -5*a)
    # A congruence for T_1+T_2 at (3/2,1) gives E_1=1/2.
    a, b = 3, 2
    assert gcd(a*b, 5) == 1 and (a+b)%5 == 0 and Q(1, b).denominator == 2
    assert Q(2, 3**33)*Q(9, 8*33) < Q(1, 10**12)
    assert Q(4, 7)**4 < Q(1, 4)


def sampling():
    """Recompute both signed means over all subsets using exact endpoints.

    The probability of a row is a rational number varying with its speed.
    We use the same fifteen finite tables as the historical audit. The
    independent computation checks both variances, with a separate bound
    for the linear correction term. It has no interpolation or limit step.
    """
    instances = ((1, 2, 3, 4), (2, 4, 7, 9, 13), (3, 5, 8, 10, 17),
                 (11, 13, 17, 19, 23), (6, 10, 15, 21, 35))
    checks = pairs = diagonal = subsets = 0
    for N, rows in product((5, 9, 14), instances):
        pts = {Q(0), Q(1)}
        for v in rows:
            for j in range(v):
                pts.update(Q(j*N+sign, N*v) % 1 for sign in (-1, 1))
        cuts = sorted(pts)
        lengths = Counter()
        for left, right in zip(cuts, cuts[1:]):
            t = (left+right)/2
            active = frozenset(v for v in rows if abs(v*t-round(v*t)) <= Q(1, N))
            lengths[active] += right-left
        assert sum(lengths.values()) == 1
        mu = Q(2, N)
        for i in rows:
            signed = {A: N*((i in A)-mu)*w for A, w in lengths.items()}
            assert sum(signed.values()) == 0
            linear = {v: sum(w for A, w in signed.items() if v in A) for v in rows}
            heights = {v: max(v, i)//gcd(v, i) for v in rows}
            for v in rows:
                assert abs(linear[v]) <= Q(4, heights[v])
                pairs += 1
                diagonal += int(i == v)
            for d in (1, 2, 4):
                keep = tuple(v for v in rows if heights[v] > d)
                p = {v: Q(1+v%4, 7) for v in keep}
                U = sum(w*prod(1-p[v] for v in A if v in p) for A, w in signed.items())
                V = U+sum(p[v]*linear[v] for v in keep)
                sum_x = sum_y = var_x = var_y = var_delta_samples = Q(0)
                for mask in product((0, 1), repeat=len(keep)):
                    subsets += 1
                    S = frozenset(v for v, b in zip(keep, mask) if b)
                    rate = prod(p[v] if v in S else 1-p[v] for v in keep)
                    X = sum(w for A, w in signed.items() if S.isdisjoint(A))
                    Y = sum(w*max(len(S & A)-1, 0) for A, w in signed.items())
                    assert Y-X == sum(linear[v] for v in S)
                    sum_x += rate*X
                    sum_y += rate*Y
                    var_x += rate*(X-U)**2
                    var_y += rate*(Y-V)**2
                    var_delta_samples += rate*((Y-X)-(V-U))**2
                assert sum_x == U and sum_y == V
                assert var_x <= 4*(Q(8, N)+Q(2, d))
                var_delta = sum(p[v]*(1-p[v])*linear[v]**2 for v in keep)
                assert var_delta == var_delta_samples
                assert var_y <= 2*(var_x+var_delta)
                checks += 1
    assert (pairs, diagonal, checks, subsets) == (348, 72, 216, 2802)
    print('covariance entries', pairs, 'including', diagonal, 'diagonal entries')
    print('joint mean/variance checks', checks, 'subset evaluations', subsets)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError('Run without -O so all assertions are active.')
    parameters()
    determinant()
    derivative()
    sampling()
    print('Finite checks passed.')
