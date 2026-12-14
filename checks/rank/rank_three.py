"""Certify the five rank-three ternary support profiles using exact integer arithmetic."""

from collections import Counter
from functools import lru_cache
from fractions import Fraction
from itertools import combinations, product
from math import gcd


PROFILES = ((3, 3, 3), (3, 3, 5), (3, 3, 7), (3, 5, 5), (5, 5, 5))
COLUMNS = (
    (1, 0, 0), (0, 1, 0), (0, 0, 1),
    (1, 1, 0), (1,-1, 0), (1, 0, 1), (1, 0,-1), (0, 1, 1), (0, 1,-1),
    (1, 1, 1), (1, 1,-1), (1,-1, 1), (1,-1,-1),
)
LEVEL = 15
DENOMINATOR = 3 * 2**LEVEL
PAIR_WEIGHTS = tuple(
    (-1)**s * (14 + 3*s) * 2**(LEVEL + 1 - s) for s in range(LEVEL + 1)
)


def multiplicities(s1, s2, s3):
    """Split triples and pairs, then fill the three singlet counts uniquely."""
    for t in range(min(s1, s2, s3) + 1):
        a, b, c = s1 - t, s2 - t, s3 - t
        for p12 in range(min(a, b) + 1):
            for p13 in range(min(a - p12, c) + 1):
                for p23 in range(min(b - p12, c - p13) + 1):
                    singles = (a - p12 - p13, b - p12 - p23, c - p13 - p23)
                    for i, j, k in product(range(p12+1), range(p13+1), range(p23+1)):
                        pairs = (i, p12-i, j, p13-j, k, p23-k)
                        for h in range(t+1):
                            for l in range(t-h+1):
                                for m in range(t-h-l+1):
                                    yield singles + pairs + (h, l, m, t-h-l-m)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(a, b):
    return (a[1]*b[2] - a[2]*b[1],
            a[2]*b[0] - a[0]*b[2],
            a[0]*b[1] - a[1]*b[0])


@lru_cache(maxsize=None)
def word_supports(active):
    """Return one entry per opposite pair, keeping possible repeated support sets."""
    for i, j, k in combinations(active, 3):
        u, v, w = COLUMNS[i], COLUMNS[j], COLUMNS[k]
        dual = (cross(v, w), cross(w, u), cross(u, v))
        determinant = dot(u, dual[0])
        if determinant:
            break
    else:
        return None
    allowed = (-abs(determinant), 0, abs(determinant))
    # COLUMNS also enumerates one representative per +/- pair of pivot assignments.
    supports = []
    for values in COLUMNS:
        numerator = tuple(sum(values[s]*dual[s][h] for s in range(3)) for h in range(3))
        resolved = [(index, dot(numerator, COLUMNS[index])) for index in active]
        if all(value in allowed for _, value in resolved):
            supports.append(tuple(index for index, value in resolved if value))
    return tuple(supports)


def profile_summary(profile, masks):
    total = independent = eligible = equality = 0
    best = witness = None
    for counts in multiplicities(*profile):
        total += 1
        active = tuple(i for i, n in enumerate(counts) if n)
        supports = word_supports(active)
        masks[active] = supports
        if supports is None:
            continue
        independent += 1
        sizes = [sum(counts[i] for i in support) for support in supports]
        if min(sizes) <= 2:
            continue
        eligible += 1
        value = 14 * 2**LEVEL + sum(PAIR_WEIGHTS[s] for s in sizes)
        if value == 0:
            equality += 1
        if best is None or value < best:
            best = value
            witness = counts, dict(sorted(Counter(sizes).items()))
    return total, independent, eligible, equality, Fraction(best, DENOMINATOR), witness


def independent_total(profile):
    """Coefficient of x^s1 y^s2 z^s3 in the unbounded column product."""
    ways = Counter({(0, 0, 0): 1})
    for column in COLUMNS:
        step = tuple(int(x != 0) for x in column)
        for pos in product(*(range(s + 1) for s in profile)):
            previous = tuple(x - dx for x, dx in zip(pos, step))
            if min(previous) >= 0:
                ways[pos] += ways[previous]
    return ways[profile]


def independent_rational_words():
    """Enumerate possible reduced coefficients using coarse Cramer/Hadamard bounds."""
    forms = []
    for d in range(1, 6):
        for p in product(range(-6, 7), repeat=3):
            if next((x for x in p if x), 0) <= 0 or gcd(d, *p) != 1:
                continue
            values = tuple(dot(p, col) for col in COLUMNS)
            allowed = sum(1 << i for i, value in enumerate(values) if value in (-d, 0, d))
            nonzero = sum(1 << i for i, value in enumerate(values) if abs(value) == d)
            if allowed.bit_count() >= 3:
                forms.append((allowed, nonzero))
    return forms


def verify_masks(masks):
    forms = independent_rational_words()
    checked = 0
    for active, first in masks.items():
        if first is None:
            continue
        mask = sum(1 << i for i in active)
        other = Counter(mask & nonzero for allowed, nonzero in forms if (mask & ~allowed) == 0)
        pivot = Counter(sum(1 << i for i in support) for support in first)
        if pivot != other:
            raise AssertionError(("rational section mismatch", active))
        checked += 1
    return checked


def actual_example(speeds, param_a, param_b, expected_histogram):
    words = [
        w for w in product((-1, 0, 1), repeat=len(speeds))
        if next((x for x in w if x), 0) == 1 and dot(w, speeds) == 0
    ]
    if any(dot(w, param_a) or dot(w, param_b) for w in words):
        raise AssertionError("a relation is outside the stated span")
    sizes = Counter(sum(x != 0 for x in w) for w in words)
    if sizes != expected_histogram:
        raise AssertionError((speeds, sizes))
    a = 1 + sum((-1)**s * Fraction(2*m, 2**s) for s, m in sizes.items())
    b = sum((-1)**s * Fraction(2*m*s, 2**s) for s, m in sizes.items())
    print("speeds", speeds, "A", a, "B", b, "-2B/A", -2*b/a)


def main():
    masks = {}
    for profile in PROFILES:
        total, independent, eligible, equality, best, witness = profile_summary(profile, masks)
        print(profile, "total", total, "independent", independent, "eligible", eligible,
              "equality", equality, "minimum", best)
        print("  counts", witness[0], "projective support histogram", witness[1])
        if total != independent_total(profile):
            raise AssertionError(("generating function mismatch", profile))
        if best < 0:
            raise ValueError("negative certificate")
    print("independent rational-section checks:", verify_masks(masks), "rank-three masks")
    actual_example((1, 4, 5, 6, 9), (1, 0, 1, 2, 1), (0, 1, 1, 1, 2), {3: 3, 4: 1})
    actual_example((1, 3, 4, 7, 10, 11), (1, 0, 1, 1, 1, 2), (0, 1, 1, 2, 3, 3),
                   {3: 5, 4: 3, 6: 2})


if __name__ == "__main__":
    main()
