"""Exact integer checks of the section basis and shifts. No external dependencies."""
from itertools import product
from math import comb, prod
from functools import lru_cache


if not __debug__:
    raise RuntimeError("Verification needs assertions. Omit -O and -OO.")


def bc(n, k):
    if n < 0:
        return (-1) ** k * comb(k - n - 1, k)
    return comb(n, k)


@lru_cache(None)
def points(b):
    return list(product(*(range(u + 1) for u in b)))


@lru_cache(None)
def ranks(b):
    acc = [1]
    for n in b:
        a = [0] * (len(acc) + n)
        for i, c in enumerate(acc):
            for j in range(n + 1):
                a[i + j] += c
        acc = a
    return acc


def rt(b, t):
    v = min(t, sum(b) - t)
    a = ranks(b)
    return a[t], v * a[t] - sum(a[:v])


@lru_cache(None)
def basis(b, t):
    # Store the nested choices of j and their total degree.
    if len(b) == 1:
        return [(0, ())]
    rows = []
    for j in range(min(t, b[0], b[1]) + 1):
        a = (b[0]+b[1]-2*j,)+b[2:]
        for d, js in basis(a, t - j):
            rows.append((d+j, (j,)+js))
    return rows


def evaluate(js, e):
    a, p = e[0], 1
    for j, b in zip(js, e[1:]):
        p *= bc(a, j)
        a += b-j
    return p


def inverse_u(a):
    # Fraction-free Gauss-Jordan, exact division at each step.
    n = len(a)
    m = [r[:] + [int(i == j) for j in range(n)] for i, r in enumerate(a)]
    last = 1
    for i in range(n):
        row = next(j for j in range(i, n) if m[j][i])
        m[row], m[i] = m[i], m[row]
        h = m[i][i]
        for j in range(n):
            if i == j:
                continue
            x = m[j][i]
            r = [h * z - x * w for z, w in zip(m[j], m[i])]
            assert all(z % last == 0 for z in r)
            m[j] = [z // last for z in r]
        last = h
    assert abs(last) == 1
    return [[z // last for z in r[n:]] for r in m]


def check_basis(b, t):
    es = [e for e in points(b) if sum(e) == t]
    ss = [tuple(u-z for u, z in zip(b, e)) if 2*t > sum(b) else e for e in es]
    v = min(t, sum(b)-t)
    rows = basis(b, v)
    dims = ranks(b)
    assert all(sum(c <= d for c, _ in rows) == dims[d] for d in range(v+1))
    assert rt(b, t) == (len(rows), sum(d for d, _ in rows))
    matrix = [[evaluate(js, e) for e in ss] for _, js in rows]
    inv = inverse_u(matrix)
    assert all(sum(a*b for a, b in zip(r, col)) == (i == j)
               for i, r in enumerate(matrix) for j, col in enumerate(zip(*inv)))
    # Inverse has columns indexed by basis functions. No high degree coefficient
    # can occur when a low-degree binomial row is expanded in the full basis.
    ct = 0
    for f in points(b):
        if sum(f) >= v:
            continue
        vals = [prod(comb(u, a) for u, a in zip(e, f)) for e in es]
        for j, (d, _) in enumerate(rows):
            if d > sum(f):
                assert sum(z * r[j] for z, r in zip(vals, inv)) == 0
                ct += 1
    return len(rows), ct


def diff3(arr):
    return [arr[i+3]-3*arr[i+2]+3*arr[i+1]-arr[i] for i in range(len(arr)-3)]


def check_shift(m, f):
    # Check the predicted second and third differences on eight consecutive levels.
    rs, ts = [], []
    M = sum(m)
    for k in range(M+2, M+10):
        r, t = rt((k,)*4, 2*k)
        x, y = rt(tuple(k-v for v in m), 2*k-f)
        rs.append(r-x)
        ts.append(t-y)
    assert all(rs[i+2] - 2*rs[i+1] + rs[i] == M for i in range(len(rs)-2))
    assert all(x == 5*M for x in diff3(ts))


def main():
    count = rank = ct = 0
    for n in range(1, 6):
        for b in product(range(4 if n <= 4 else 3), repeat=n):
            if max(ranks(b)) > 35:
                continue
            for t in range(sum(b)+1):
                r, c = check_basis(b, t)
                rank += r
                ct += c
                count += 1
    assert (count, rank, ct) == (3652, 18387, 100174)
    print(f"sections={count}, total_basis_rank={rank}, exact_zero_coefficients={ct}")
    count = 0
    for m in product(range(4), repeat=4):
        for f in range(max(m), sum(m)+1):
            check_shift(m, f)
            count += 1
    assert count == 1122
    print(f"shift_shapes={count}, levels_per_shape=8, all integer tests passed.")


if __name__ == '__main__':
    main()
