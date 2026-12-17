"""Exact integrals for three cuts of a fixed translated-offset model.

The offsets define a continuous integral, without the finite-table
approximation or a representative or height filter. For a fixed exit
offset a, put d = b-a for a probe b and h = c-a for each other c in the
exit set. The pieces use signed phases in [-N/2, N/2).
"""

from fractions import Fraction as Q
from math import gcd


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

N = 64
M = Q(5, 2)
DELTA = Q(1, 16)
P = Q(1, 7)
POINTS = (1, 14, 26, 38, 53, 74, 85, 97)
CUTS = ((1, 14, 53, 97), (1, 14, 26, 38), (1, 26, 53, 85))


def kernel(u, rad, width, delta):
    if abs(u) < delta or abs(u) > width - delta:
        return Q(0)
    return (1 if u > 0 else -1) * (min(abs(u), rad) - rad * abs(u) / width)


def primitive(u, rad, width):
    s = min(abs(u), width)
    return (s**2 - max(Q(0), s - rad)**2 - rad * s**2 / width) / 2


def knots(rad, width, delta):
    return (-width+delta, -rad, -delta, delta, rad, width-delta)


def pieces(points, lo, hi):
    edges = sorted({lo, hi} | {p for p in points if lo < p < hi})
    for left, right in zip(edges, edges[1:]):
        yield (left + right) / 2, right - left


def directional(beta, rad, width, delta):
    edges = [1 + (u-1)/beta for u in knots(rad, width, delta)]
    return sum(length * kernel(1-beta*(1-w), rad, width, delta)
               for w, length in pieces(edges, -1+delta, 1-delta))


def centered(x):
    return (x + N//2) % N - N//2


def direct_time(d, hs, rad):
    """Integrate directly on the common time interval [0, 1]."""
    edges = []
    for h in [d] + hs:
        heights = (knots(rad, M, DELTA) if h == d else (-1+DELTA, 1-DELTA))
        for k in range(min(0, h)-1, max(0, h)+2):
            edges.extend((u+N*k-1)/(N*h) for u in heights)
    out = Q(0)
    for t, length in pieces(edges, Q(0), Q(1)):
        w = kernel(centered(1+N*d*t), rad, M, DELTA)
        if w:
            m = sum(abs(centered(1+N*h*t)) <= 1-DELTA for h in hs)
            out += N * length * w * (1-(1-P)**m)
    return out


def by_residue(d, hs, rad):
    """Integrate on each residue branch, preserving simultaneous hits."""
    out = linear_zero = Q(0)
    nonzero = multiple = 0
    for i in range(abs(d)):
        q = abs(d) // gcd(abs(d), i)
        edges = list(knots(rad, M, DELTA))
        for h in hs:
            base = 1 + Q(N*h*i, abs(d))
            assert 1+abs(Q(h, d))*(M+1) < N//2
            for k in range(base//N - 1, base//N + 3):
                edges.extend(1 + (w+N*k-base)*d/h for w in (-1+DELTA, 1-DELTA))
        for u, length in pieces(edges, -M, M):
            w = kernel(u, rad, M, DELTA)
            if not w:
                continue
            hit = [h for h in hs
                   if abs(centered(1+Q(N*h*i, abs(d))+h*(u-1)/d)) <= 1-DELTA]
            # A zero residue means q divides h, without wraparound in this case.
            zero = [h for h in hs if h % q == 0 and abs(1+h*(u-1)/d) <= 1-DELTA]
            assert zero == [h for h in hit if h % q == 0]
            multiple += int(len(hit) > 1)
            nonzero += int(len(hit) > len(zero))
            out += length * w * (1-(1-P)**len(hit)) / abs(d)
            linear_zero += length * w * len(zero) / abs(d)
    return out, linear_zero, nonzero, multiple


def phi(q):
    return sum(gcd(i, q) == 1 for i in range(q))


def main():
    pair_count = alias = overlap = 0
    values = []
    for cut in CUTS:
        value = Q(0)
        for a in cut:
            hs = [c-a for c in cut if c != a]
            for b in POINTS:
                if b in cut:
                    continue
                d = b-a
                rad = Q(3, 4) if b % 2 else Q(1)
                by_t = direct_time(d, hs, rad)
                by_u, linear, residual, repeated = by_residue(d, hs, rad)
                assert by_t == by_u
                predicted = sum(
                    Q(phi(q), abs(h)) * directional(Q(d, h), rad, M, DELTA)
                    for h in hs for q in range(1, abs(d)+1)
                    if d % q == h % q == 0
                )
                assert linear == predicted
                value += by_u
                pair_count += 1
                alias += residual
                overlap += repeated
        values.append(value / N**2)
    assert values == [
        Q(48272474867278990083193, 3245575374829148027905638400),
        Q(-13720834141832147908371869, 5002923859385122902402662400000),
        Q(152233709705458592230556479, 6920358370129600159363891200000),
    ]
    assert (pair_count, alias, overlap) == (48, 701, 226)
    print(f"PASS {pair_count} pairs, {alias} cells with nonzero residues, "
          f"{overlap} cells with multiple hits")
    betas = {Q(d, h) for d in range(-12, 13) for h in range(-12, 13)
             if d and h and d != h}
    count = 0
    for width in (Q(5, 2), Q(3), Q(9, 2)):
        for rad in (Q(3, 4), Q(1)):
            for beta in betas:
                left = directional(beta, rad, width, Q(0))
                left += directional(1-beta, rad, width, Q(0))
                right = (primitive(Q(1), rad, width) - primitive(1-2*beta, rad, width))
                right /= beta * (1-beta)
                assert left == right and left > 0
                count += 1
    assert count == 1086
    print(f"PASS {count} positive paired directional integrals")


if __name__ == "__main__":
    main()
