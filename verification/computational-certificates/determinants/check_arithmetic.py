"""Exact checks for the expository examples and numerical comparisons.

Run python -B check_arithmetic.py. Requires an ordinary Python 3 interpreter.
These tests verify arithmetic on the stated finite inputs. They do not
establish the asymptotic reductions or any external preprint theorem.
"""

from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import gcd, prod


def determinant(rows):
    n = len(rows)
    return sum(
        (-1) ** sum(a > b for a, b in combinations(perm, 2))
        * prod(rows[i][j] for i, j in enumerate(perm))
        for perm in permutations(range(n))
    )


def check_digits():
    speeds, numerators = (8, 27, 35), (3, 10, 13)
    for v in (speeds, numerators):
        assert v[0] + v[1] == v[2]
    assert all(abs(a * Q(3, 8) - m) <= Q(1, 4)
               for a, m in zip(speeds, numerators))
    assert len({Q(m, a) % 1 for a, m in zip(speeds, numerators)}) == 3
    assert [(x - x**7) // 7 % 7 for x in numerators] == [3, 4, 2]
    cases = 0
    for p in (2, 3, 5, 7, 11, 13):
        def digit(x):
            return (x - x**p) // p
        for x in range(p * p):
            assert (digit(x) - digit(x % p)) % p == x // p
            for y in range(p * p):
                carry = (x**p + y**p - (x + y)**p) // p
                assert digit(x + y) == digit(x) + digit(y) + carry
                rhs = x * digit(y) + y * digit(x) - p * digit(x) * digit(y)
                assert digit(x * y) == rhs
                cases += 1
    print("Digit addition and multiplication pairs", cases)


def check_carry_minors():
    cases = 0
    points = [(0, 1), (1, 0), (1, 1), (1, 3), (1, 5), (2, 1), (3, 2)]
    for p in (2, 3, 5):
        def digit(x):
            return (x - x**p) // p

        def valuation(x):
            assert x != 0
            j = 0
            while x % p == 0:
                x //= p
                j += 1
            return j

        matrix = []
        for x, y in points:
            matrix.append([digit(p*x) - p*digit(x), digit(p*y) - p*digit(y)]
                          + [digit(y + j*x) - digit(y) - digit(j*x)
                             for j in range(1, p)])
        for size in range(1, p+2):
            for labels in combinations(range(len(points)), size):
                minors = []
                for I in combinations(range(p+1), size):
                    rows = [[matrix[j][i] for i in I] for j in labels]
                    minor = determinant(rows)
                    if minor:
                        minors.append(valuation(minor))
                expected = sum(valuation(points[i][0] * points[j][1]
                                         - points[i][1] * points[j][0])
                               for i, j in combinations(labels, 2))
                assert minors and min(minors) == expected
                cases += 1
    print("Carry-matrix column subsets", cases)


def levels(capacities):
    # Sliding-window convolution gives all section sizes independently.
    result = [1]
    for cap in capacities:
        row = [0] * (len(result) + cap)
        value = 0
        for i in range(len(row)):
            if i < len(result):
                value += result[i]
            if i > cap:
                value -= result[i-cap-1]
            row[i] = value
        result = row
    return result


def indices(caps, s):
    coeff = levels(caps)
    v = min(s, sum(caps) - s)
    rank = coeff[s]
    t = sum(j * (coeff[j] - (coeff[j-1] if j else 0))
            for j in range(v+1))
    first_two = levels(caps[:2])
    tails = levels(caps[2:])
    blocks = [(l, first_two[s-j] if 0 <= s-j < len(first_two) else 0)
              for j, l in enumerate(tails)]
    assert rank == sum(l * n for l, n in blocks)
    b = sum(l * n * (n-1) // 2 for l, n in blocks)
    return rank, t, b


def check_quotient():
    # At (3/2,1,1), F(t+5(u,v,w)) has these nonzero coefficients.
    # Order of entries is u, v, v^2, vw, w^2, uv.
    local_coeffs = (50, -75, 25-375, -50, 25, 250)
    assert gcd(*local_coeffs) == 25
    assert Q(10, 2) == 25 // gcd(25, 5)
    assert indices((1, 2, 3), 3) == (6, 9, 2)
    assert indices((0, 0, 1), 1) == (1, 0, 0)
    rows = []
    for j in range(-2, 3):
        z = 1 + 35*j
        x = Q(3-245*j*j, 2)
        assert (1-z)**2 + 5*(2*x-3) == 0
        assert gcd(x.numerator * x.denominator * z, 35) == 1
        assert (2*x-3) % 35 == 0 and z % 35 == 1
        values = [z**3, z**2, z, x*z**2, x*z, x]
        row = [Q(v) * x.denominator for v in values]
        assert all(v.denominator == 1 for v in row)
        rows.append([int(v) for v in row])
    minors = [determinant([r[:i]+r[i+1:] for r in rows]) for i in range(6)]
    common = gcd(*minors)
    assert common == 2**6 * 3**2 * 5**7 * 7**11
    assert common % (5**7 * 7**2) == 0 and common % 5**8 != 0
    assert [(-1)**i*value//common for i, value in enumerate(minors)] == [
        1, -2, -14, 0, 10, 0]
    print("Six maximal minors", minors)
    print("Their gcd", common)


def check_projections():
    # The four-row domain is a simplex. Cutting at lambda=.003 gives
    # the six vertices for the five-row domain including zero.
    for r in (4, 5):
        top = Q(".072") if r == 4 else Q(".003")
        for lam in (Q(0), top):
            rem = Q(".144") - 2*lam
            for ell, c in set([(0, 0), (rem, 0), (0, rem/2)]):
                ell, c = Q(ell), Q(c)
                d = 2-2*lam-ell-c
                q0 = Q("2.856")-ell
                L = 1-r*lam-(ell+c)/2
                beta = d-q0/2
                sigma = (Q(".57")-ell/5)/8
                t1, t2 = L/2, L-beta+sigma
                h0 = Q(".468")-2*lam-(ell+c)/4
                assert L-beta >= Q(".212")
                assert h0 >= Q(".324")
                assert min(t1, t2)-h0 >= Q(1, 32)-(r-4)*lam > 0
                for i, value in [
                    (4, 3*d-2*q0),
                    (5, 3*d-Q(17,10)*q0-Q(2,5)*(1-lam-ell-c)),
                    (6, 3*d-Q(13,6)*q0+Q(4,3))]:
                    assert max(0,value)**2 < i*h0**2
                threshold = Q("1.421")+4*(lam if r == 4 else 0)+ell+5*c
                assert min(4*(t-Q(3,2)*d+q0) for t in (t1,t2)) >= threshold
    assert 6*Q(".468")**2 - Q(859,750)**2 == Q(53,22500)
    print("Four- and five-row projection comparisons passed")


def check_forcing():
    for caps, expected, loss, mult, coefficients in [
        ((1000, 1000, 600, 600), (289201801, 281905600900, 119256670400),
         Q(".0005"), 20000,
         (Q(-5631624824,5),448419081600,121188945500,403094546400,281905600900)),
        ((16, 16, 8, 8, 8), (9753, 172620, 62874), Q(".01"), 1000,
         (Q(453999,50),231798,69027,241647,172620))]:
        s = sum(caps)//2
        R,T,B = indices(caps,s)
        assert (R,T,B) == expected
        assert Q(4*R+1,mult*R) < loss/2
        cs = (Q("2.856")*T+(1-loss)*B-2*s*R, 2*s*R-len(caps)*B,
              s*R-T-Q(B,2), s*R-Q(B,2), T)
        assert cs == coefficients
        if len(caps) == 4:
            assert cs[0] + Q(".003")*cs[1] == 218932280
        else:
            assert Q("2.856")*T-2*s*R == Q("-53165.28")
        print("R, T, B for", caps, expected)


def check_limit():
    # Differentiate coefficient lists at x=1, y=1/2 in direction (1,1).
    x,y = Q(1), Q(1,2)
    def values(terms):
        val = sum(c*x**i*y**j for c,i,j in terms)
        dot = sum(c*x**i*y**j*(i/x+j/y) for c,i,j in terms)
        return val,dot
    s0,ds = values([(1,1,0), (Q(3,2),0,1)])
    V,dV = values([(1,1,3),(-Q(13,32),0,4)])
    _,dB = values([(Q(1,2),2,3),(-Q(13,32),1,4),(Q(1,8),0,5)])
    _,dprod = values([(Q(1,2),2,3)])
    dT = ds*V+s0*dV-dprod
    assert (s0,V,dV,dT,dB) == (Q(7,4),Q(51,512),Q(43,64),Q(947,1024),Q(159,512))
    assert [v*510/(5*V) for v in (dT,dB,s0*dV)] == [947,318,1204]
    cs = (947*Q("2.856")+318-1204*2, 1204*2-318*5,
          1204-947-318//2, 1204-318//2, 947)
    assert cs == (Q("614.632"),818,98,1045,947)
    assert cs[0]-510*Q(6,5) == Q("2.632")
    print("Five-coordinate constant and margin", cs[0], cs[0]-612)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that all checks are active")
    check_digits()
    check_carry_minors()
    check_quotient()
    check_projections()
    check_forcing()
    check_limit()
    print("All finite arithmetic checks passed")

