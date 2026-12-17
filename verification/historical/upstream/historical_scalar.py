"""Verify a dyadic certificate for the earlier variable-span scalar bound.

The certificate provides all the choices. This verifier does no optimization.
Each segment is (c_left, c_right, d_left, d_right) in hundredths.
Each leaf lists its binary path, k, ell, recovery flag and loss rule.
Successive bits cut the coordinates r, s, t, r, s, t, ... at their midpoints.
"""

from fractions import Fraction as F
from itertools import combinations, product
from math import lcm


CERTIFICATE = (
    ((0, 62, 38, 38), """
000 9 2 0 P
0010 7 4 1 P
0011 7 4 1 P
010 9 2 0 P
0110 7 4 1 P
01110 7 4 1 P
011110 7 3 1 P
011111 5 2 1 P
100 9 2 0 P
10100 5 2 0 P
101010 9 3 0 P
101011 5 2 0 P
1011 7 2 0 P
110 9 2 0 P
111000 9 3 1 P
111001 5 2 0 P
11101000 9 3 1 P
111010010 9 2 0 P
111010011 7 2 1 P
1110101 9 2 1 P
1110110 5 2 1 P
111011100 7 2 0 P
111011101 7 3 1 P
111011110 7 2 1 P
111011111 7 3 1 P
11110 7 2 0 P
111110 9 2 0 P
111111 7 2 0 P
"""),
    ((62, 98, 38, 2), """
00 11 2 0 P
010 13 2 0 P
011 11 2 0 P
100 81 2 0 P
1010 15 2 0 P
101100 67 2 0 P
1011010 21 2 0 P
1011011 67 2 0 P
101110 67 2 0 P
1011110 21 2 0 P
1011111 67 2 0 P
110 55 2 0 P
1110 15 2 0 P
1111 55 2 0 P
"""),
    ((0, 45, 38, 38), """
0 7 4 1 0
100 9 2 0 0
10100 5 2 1 0
101010 9 3 1 0
101011 5 2 1 0
10110 7 3 0 0
101110 9 2 0 3
101111 7 3 1 0
110 9 2 0 4
111000 7 2 1 0
111001 5 2 1 0
11101000 7 2 1 0
111010010 9 2 1 0
111010011 7 3 1 0
11101010 7 2 1 0
111010110 9 2 0 4
111010111 7 2 1 4
111011 5 2 1 4
111100 7 2 0 4
111101 5 2 1 4
11111000 7 2 0 4
111110010 9 2 0 4
1111100110 7 2 1 4
11111001110 7 2 0 4
111110011110 9 2 0 4
111110011111 7 2 0 4
11111010 9 2 0 4
111110110 9 2 0 4
111110111 9 2 1 4
11111100 5 2 1 4
1111110100 5 2 1 4
111111010100 7 2 0 4
111111010101 7 3 1 4
111111010110 7 2 0 4
111111010111 5 2 0 4
111111011 7 3 1 4
111111100 7 2 0 4
111111101 5 2 0 4
111111110 7 2 0 4
111111111 5 2 0 4
"""),
    ((45, 75, 38, 25), """
000 9 2 0 0
001 7 2 0 0
010 13 2 0 3
01100 7 2 0 4
01101000 9 2 0 4
011010010 9 2 0 4
011010011 9 2 0 4
01101010 9 2 0 4
011010110 11 2 0 4
0110101110 9 2 0 4
01101011110 9 2 0 4
011010111110 11 2 0 4
011010111111 9 2 0 4
011011 7 2 0 4
011100 9 2 0 4
011101 7 2 0 4
01111000 9 2 0 4
011110010 11 2 0 3
011110011 11 2 0 4
01111010 11 2 0 4
011110110 13 2 0 3
011110111 11 2 0 3
0111110 7 2 0 3
0111111 9 2 0 3
100 11 2 0 4
1010 9 2 0 4
1011 11 2 0 4
110 19 2 0 3
111000 11 2 0 4
111001 9 2 0 4
1110100 13 2 0 3
1110101 15 2 0 3
111011 9 2 0 3
11110 13 2 0 3
111110 17 2 0 3
111111 11 2 0 3
"""),
    ((75, 98, 25, 2), """
00 19 2 0 4
010 31 2 0 3
0110 21 2 0 3
0111 25 2 0 3
100 151 2 0 0
1010 25 2 0 4
10110 81 2 0 0
10111 81 2 0 4
110 101 2 0 3
1110 37 2 0 3
1111 81 2 0 3
"""),
)


EXPECTED = (
    ((0, 62, 38, 38), 28, F(92791999, 10000000000)),
    ((62, 98, 38, 2), 14, F(1242390293, 40000000000)),
    ((0, 45, 38, 38), 40, F(43810466811, 8192000000000)),
    ((45, 75, 38, 25), 36, F(733643621, 102400000000)),
    ((75, 98, 25, 2), 11, F(8276283, 400000000)),
)
FEE = F(63, 10**6)
DEGREES = (3, 2, 2)
NODES = tuple(product(range(4), range(3), range(3)))


def check_residue_counts():
    """A run over one full common multiple checks the three loss constants."""
    for r, moduli, delta in (
        (2, (1, 2), F(1, 2)),
        (3, (1, 2, 3, 5), F(4, 5)),
        (4, (1, 3, 4, 5, 7), F(6, 5)),
    ):
        period = lcm(*moduli)
        count = sum(not any(n % q == 0 and n <= q * period for q in moduli)
                    for n in range(1, r * period + 1))
        assert count == delta * period
        assert delta == r + sum(
            (-1)**j * F(min(r, min(part)), lcm(*part))
            for j in range(1, len(moduli) + 1) for part in combinations(moduli, j)
        )


def score(segment, point, k, ell, recover, rule):
    r, s, t = point
    c0, c1, d0, d1 = segment
    c, d = (c0 + (c1 - c0)*r)/100, (d0 + (d1 - d0)*r)/100
    b = c*s
    a, m, y = c-b, 2-c-d, 1-d+(1-c)*t
    loss = {
        "P": b*b/4,
        "0": 0,
        "2": (b-F(1, 2)-b*b/4)/2,
        "3": (b-F(1, 3)-2*b*b/5)/4,
        "4": (b-F(1, 4)-3*b*b/5)/5,
    }[rule]
    K, H = (k+2)**2 // 4, (ell+1)**2 // 4

    def value(w):
        return (k*y*y - (k-ell)*(a*y*y+b*m*m) - m**3
                + 6*recover*(m-y)*(y-1)
                + K*((1-w)*(1-y)-d*d/2) - H*y*w
                - FEE*(k*y*y+6*(m-y)*y))

    return value(0), value(c-loss)


def controls(values):
    """Invert the collocation map at equally spaced nodes on each axis."""
    data = dict(zip(NODES, values, strict=True))
    for axis, n in enumerate(DEGREES):
        for p in NODES:
            if p[axis]:
                continue
            line = [p[:axis]+(i,)+p[axis+1:] for i in range(n+1)]
            if n == 2:
                a, b, c = (data[x] for x in line)
                data[line[1]] = 2*b-(a+c)/2
            else:
                assert n == 3
                a, b, c, d = (data[x] for x in line)
                data[line[1]] = (18*b-9*c-5*a+2*d)/6
                data[line[2]] = (18*c-9*b-5*d+2*a)/6
    return tuple(data.values())


def check_tree(segment, leaves, planar):
    paths = {row[0] for row in leaves}
    assert len(paths) == len(leaves)
    assert all(set(path) <= {"0", "1"} for path in paths)
    assert all(path[:j] not in paths for path in paths for j in range(len(path)))
    assert sum(F(1, 2**len(path)) for path in paths) == 1
    smallest = None
    for path, kk, ll, flag, rule in leaves:
        k, ell, recover = map(int, (kk, ll, flag))
        assert 4 <= k <= 6013 and 0 <= ell <= k and recover in (0, 1)
        assert rule in (("P",) if planar else ("0", "2", "3", "4"))
        low = [F(0)]*3
        step = [F(1)]*3
        for i, bit in enumerate(path):
            j = i % 3
            step[j] /= 2
            low[j] += int(bit)*step[j]
        values = []
        for node in NODES:
            point = tuple(low[i]+step[i]*node[i]/n for i, n in enumerate(DEGREES))
            values.append(score(segment, point, k, ell, recover, rule))
        for endpoint in zip(*values):
            bound = min(controls(endpoint))
            assert bound > F(1, 200), (segment, path, bound)
            smallest = bound if smallest is None else min(smallest, bound)
    return smallest


def check_tail():
    """Check signs used in the separate scalar estimate for 0.98 < c <= 1."""
    xi = F(1, 10000)
    assert F(627, 1000)*xi + 2*xi**2/(9-6*xi) < FEE
    for d, expected in ((F(1, 1000), F(55043, 500000)),
                        (F(1, 50), F(123709, 500000))):
        assert 9-(6+13*d)*(1+2*d) > 0
        assert F(1, 2)-11*d-32*d*d-FEE*(6/d+14) == expected > F(1, 10)


def main():
    check_residue_counts()
    minima = []
    total = 0
    for idx, ((segment, data), (target, count, expected)) in enumerate(
        zip(CERTIFICATE, EXPECTED, strict=True)
    ):
        leaves = [line.split() for line in data.strip().splitlines()]
        assert segment == target and len(leaves) == count
        result = check_tree(segment, leaves, idx < 2)
        assert result == expected
        minima.append(result)
        total += count
    check_tail()
    print(f"PASS historical scalar inequality | {total} leaves | "
          f"{2*len(NODES)*total} coefficients | minimum {min(minima)}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    main()
