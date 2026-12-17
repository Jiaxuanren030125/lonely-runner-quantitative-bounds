"""Balanced four-row determinants and three historical exponent calculations.

Small matrices are evaluated over the integers. At k=80 and k=500 only
the section dimensions and the inequalities are evaluated.
"""
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import islice, product
from math import comb, gcd, prod


@cache
def section(k):
    # Coefficients of (1+x+...+x^k)^4 by four exact box convolutions.
    counts = [1]
    for _ in range(4):
        sums = [0]
        for x in counts:
            sums.append(sums[-1]+x)
        counts = [sums[min(j+1, len(counts))]-sums[max(j-k, 0)]
                  for j in range(len(counts)+k)]
    assert counts == counts[::-1]
    R = counts[2*k]
    T = sum(R-u for u in counts[:2*k])
    lengths = [min(i+j, 2*k-i-j)+1 for i, j in product(range(k+1), repeat=2)]
    B = sum(comb(length, 2) for length in lengths)
    assert R == sum(lengths) and 3*R == (k+1)*(2*k*k+4*k+3)
    assert 2*T == (4*k+1)*R-(k+1)**4
    assert 12*B == k*(k+1)*(3*k*k+5*k+4)
    return R, T, B


def determinant(matrix):
    """Fraction-free elimination, including the sign of every pivot swap."""
    mat = [list(row) for row in matrix]
    n = len(mat)
    sign = previous = 1
    for j in range(n-1):
        pivot = next((i for i in range(j, n) if mat[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            mat[j], mat[pivot] = mat[pivot], mat[j]
            sign = -sign
        for i in range(j+1, n):
            for h in range(j+1, n):
                num = mat[i][h]*mat[j][j]-mat[i][j]*mat[j][h]
                mat[i][h], rem = divmod(num, previous)
                assert rem == 0
            mat[i][j] = 0
        previous = mat[j][j]
    return sign*mat[-1][-1]


def evaluation(k, numerators, denominators):
    return [prod(a**i*b**(k-i) for a, b, i in zip(numerators, denominators, e, strict=True))
            for e in product(range(k+1), repeat=4) if sum(e) == 2*k]


def sample(q, D, k, index):
    R, T, B = section(k)
    # SHA-256 is only a deterministic source of small integers for test data.
    def integers():
        t = 0
        while True:
            data = f"{q}/{D}/{k}/{index}/{t}".encode("ascii")
            yield int.from_bytes(sha256(data).digest()[:8], "big")
            t += 1

    stream = integers()

    def unit(modulus):
        return next(n % modulus for n in stream if gcd(n, modulus) == 1)

    multipliers = [unit(q) for _ in range(4)]
    ratio = unit(D)
    matrix = []
    assert gcd(q, D) == 1
    for _ in range(R):
        b = [unit(q*D) for _ in range(4)]
        a = [unit(D) for _ in range(4)]
        a[0] = ratio*a[1]*b[0]*pow(b[1], -1, D) % D
        v = unit(q)
        for i in range(4):
            target = multipliers[i]*v*b[i]
            a[i] += D*((target-a[i])*pow(D, -1, q) % q + q*(next(stream) % 7-3))
            assert (a[i]-target) % q == 0
        assert all(gcd(z, q*D) == 1 for z in a+b)
        assert (a[0]*b[1]-ratio*a[1]*b[0]) % D == 0
        matrix.append(evaluation(k, a, b))
    assert len(matrix) == len(matrix[0]) == R
    det = determinant(matrix)
    assert det and det % (q**T * D**B) == 0, (q, D, k, index)
    return abs(det)


def shared_modulus():
    # When q=D the two divisors cannot in general be multiplied.
    R, T, B = section(1)
    assert (R, T, B) == (6, 7, 2)
    for q in (2, 3, 5, 8, 9, 15):
        rows = islice(product((1, 1+q), repeat=4), R)
        det = abs(determinant([evaluation(1, row, (1,)*4) for row in rows]))
        assert det == q**T and det % q**(T+B) != 0


def vertices(x):
    z = F(0)
    yield z, z, z, z
    for lam, ell, c in ((z, z, z), (x/2, z, z), (z, x, z), (z, z, x/2)):
        yield x, lam, ell, c


def parameters(xi, lam, ell, c):
    return 2-2*lam-ell-c, 3-xi-ell, 1-4*lam-(ell+c)/2


def determinant_margin(k, cutoff, delta0, mu0, ratio, claimed):
    R, T, B = section(k)
    J = ratio*R
    bounds = []
    for xi, lam, ell, c in vertices(F(cutoff)):
        d, q0, m = parameters(xi, lam, ell, c)
        loss = 4*lam + ((ell+c)/2 if k == 500 else 0)
        delta, mu = F(delta0)-loss, F(mu0)-loss
        assert 0 < delta < mu < m
        assert (4*R+1)*delta/J < mu-delta
        bounds.append(q0*T+delta*B-2*k*d*R)
    assert min(bounds) == F(claimed) > 0


def curve_margins():
    # For each linear expression check all vertices of the closed simplex.
    # The bracket for sqrt(3)/4 is independent of any floating-point library.
    s0, s1 = F(".433012701892219"), F(".433012701892220")
    assert s0*s0 < F(3, 16) < s1*s1
    for mode, target, low, high in (
        (0, ".0548", ".054831", ".054832"),
        (1, ".06168", ".061689", ".061690"),
        (2, ".09282", ".0928203230", ".0928203231"),
    ):
        def limiting(x, s):
            A = s*(1+5*x/3)
            if mode == 2:
                return 1-2*A
            return (1-x)/2 - (F(56, 57) if mode == 1 else 1)*A

        assert F(target) < F(low) < F(high)
        assert limiting(F(low), s1) > 0 > limiting(F(high), s0)
        for xi, lam, ell, c in vertices(F(target)):
            d, q0, m = parameters(xi, lam, ell, c)
            beta = d-q0/2
            b = 1-xi+lam
            A = s1*(3*d-F(5, 3)*q0)
            assert A > 0
            sigma = (F(0), A/57, F(".0475"))[mode]
            assert max(2*beta/3, 2*beta-b, 0) < beta-sigma
            assert m > max(2*A, A+beta-sigma, beta)
            if mode == 1:
                assert 8*sigma < F(".1") and A-sigma == 7*8*sigma
            if mode == 2:
                assert 7*F(".38") < q0 and sigma > xi/2
                amin = m/2
                assert m-beta+sigma >= amin > 0
                for qp in (q0, F(3)):
                    gradient = 4*(amin-3*d/2+qp)
                    assert gradient >= F("1.628") and qp-gradient <= F("1.279")

    # The relaxed upper endpoints used for determinants may fail for curves.
    assert 1-2*s0*(1+F(5, 3)*F(".093")) < 0


def main():
    for k in (*range(1, 100), 500):
        section(k)
    minors = [sample(q, D, k, i)
              for q, D in ((8, 9), (9, 25), (15, 14), (18, 35), (49, 10))
              for k in (1, 2, 3) for i in range(3)]
    shared_modulus()
    assert section(80) == (354321, 35345160, 10586160)
    assert section(500) == (83834501, 52375667250, 15708521000)
    determinant_margin(80, ".055", ".88", ".94", 100, "24597")
    determinant_margin(80, ".062", ".92", ".96", 100, "200627.28")
    determinant_margin(500, ".093", ".986", ".997", 500, "302657607/4")
    R, T, B = section(80)
    assert F("2.93832")*T+F(".88")*B-320*R < 0
    curve_margins()
    print(f"PASS four rows | {len(minors)} nonzero minors | 6 noncoprime counterexamples")
    print("PASS historical margins | 100 sections | 2.9452, 2.93832, 2.90718")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    main()
