"""Exact tests for the four-coordinate surface audit.

Run with Python 3.10 or later, no options and no additional packages.
All points are deterministic rational test inputs, not speed tables.
The estimates on full families of columns are proved in the paper.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, gcd, prod
from random import Random


def check(condition, data):
    if not condition:
        raise ArithmeticError(data)


def levels(caps):
    """Convolve the full level counts by rolling integer sums."""
    counts = [1]
    for cap in caps:
        check(cap >= 0, caps)
        new, value = [], 0
        for i in range(len(counts) + cap):
            if i < len(counts):
                value += counts[i]
            if i > cap:
                value -= counts[i-cap-1]
            new.append(value)
        counts = new
    return counts


def indices(caps, s):
    histogram = levels(caps)
    v = min(s, sum(caps)-s)
    r = histogram[s]
    t = sum(j * (histogram[j] - histogram[j-1]) for j in range(1, v+1))
    leading = levels(caps[:2])
    b = sum(count * comb(leading[s-i], 2)
            for i, count in enumerate(levels(caps[2:]))
            if 0 <= s-i < len(leading))
    return r, t, b


def shift(caps, s, m, f):
    small = tuple(c - u for c, u in zip(caps, m))
    full = indices(caps, s)
    lower = indices(small, s - f)
    return (lower[0],) + tuple(a-b for a, b in zip(full, lower))


def leading(discrete, order, step):
    for _ in range(order):
        discrete = [b-a for a, b in zip(discrete, discrete[1:])]
    check(len(set(discrete)) == 1, discrete)
    return Q(discrete[0], step**order * factorial(order))


def shifted_tests():
    checked = 0
    for dim, multideg, degrees in [
        (4, (1, 1, 1, 1), (1, 2, 3)),
        (4, (2, 1, 1, 1), (2, 3)),
        (4, (2, 2, 1, 1), (2, 3, 4)),
        (4, (4, 2, 3, 1), (4, 5, 6)),
        (5, (1, 1, 1, 1, 1), (1, 2, 3, 4)),
        (5, (3, 1, 2, 1, 2), (3, 6)),
    ]:
        for f in degrees:
            results = []
            for k in range(40, 69, 4):
                caps = (k,) * 4 if dim == 4 else (k, k) + (k//2,) * 3
                rotations = []
                for j in range(dim):
                    m = multideg[j:] + multideg[:j]
                    rotations.append(shift(caps, sum(caps)//2, m, f))
                results.append(tuple(Q(sum(vals), dim) for vals in zip(*rotations)))
            m_total = sum(multideg)
            if dim == 4:
                target = (Q(2, 3), Q(m_total, 2), Q(5*m_total, 6))
            else:
                target = (Q(51, 512), Q(43*m_total, 320),
                          Q(947*m_total, 5120), Q(159*m_total, 2560))
            orders = (dim-1, dim-2, dim-1, dim-1)
            actual = tuple(leading(list(col), n, 4)
                           for col, n in zip(zip(*results), orders))
            check(actual[:len(target)] == target, (multideg, f, actual, target))
            checked += 1
    print("Shift profiles checked by finite differences:", checked)


def margins():
    four = indices((1000, 1000, 600, 600), 1600)
    five = indices((16, 16, 8, 8, 8), 28)
    check(four == (289201801, 281905600900, 119256670400), four)
    check(five == (9753, 172620, 62874), five)
    for r, (rank, idx, block), s, eps, scale, ll in [
        (4, four, 1600, Q(1, 2000), 20000, Q(3, 1000)),
        (5, five, 28, Q(1, 100), 1000, Q(0)),
    ]:
        delta = 1 - r*ll - eps
        check(Q(4*rank+1, scale*rank) < eps/2, ("layers", rank))
        surplus = Q(357, 125)*idx + delta*block - s*(2-2*ll)*rank
        check(surplus == (218932280 if r == 4 else Q(453999, 50)), surplus)
        check(min(2*s*rank-r*block, s*rank-idx-Q(block, 2),
                  s*rank-Q(block, 2), idx) > 0, ("directions", rank))
        print("Central section, rank and indices, surplus:", r, rank, idx, block,
              surplus)
    for r in (4, 5):
        vertices = set()
        for lam in [Q(0), Q(9, 125) if r == 4 else Q(3, 1000)]:
            left = Q(18, 125) - 2*lam
            for ell, c in [(Q(0), Q(0)), (left, Q(0)), (Q(0), left/2)]:
                vertices.add((lam, ell, c))
        margin = []
        for lam, ell, c in vertices:
            q0 = Q(357, 125) - ell
            d = 2-2*lam-ell-c
            b = 1-lam-ell-c
            beta, sigma = d-q0/2, (Q(57, 100)-ell/5)/8
            count = 1-r*lam-(ell+c)/2
            needed = min(count/2, count-beta+sigma)
            env = Q(117, 250)-2*lam-(ell+c)/4
            check(needed > env > 0, (r, "envelope", lam, ell, c))
            for size, content in [(4, q0), (5, 2*q0-b), (6, q0+4)]:
                height = max(0, 3*d-Q(5, 2)*q0+2*content/size)
                check(size*env**2 > height**2, ("degree", r, size))
            for q in (q0, Q(3)):
                required = 4*(needed-Q(3, 2)*d+q)
                deleted = (Q(1421, 1000) + (4*lam if r == 4 else 0)
                           + ell + 5*c + 4*(q-q0) - Q(1, 10000))
                check(required >= deleted+Q(1, 10000), ("quad", r))
                gamma = q - deleted
                margin.append(3*b - max(2*gamma, 6*gamma-2*q))
        check(min(margin) == Q(1014 if r == 4 else 924, 10000), min(margin))
        print("Stage, parameter vertices, large-modulus deletion margin:",
              r, len(vertices), min(margin))
    gap = (947*Q(357, 125) + 318 - 2*1204)/510 - Q(6, 5)
    check(gap == Q(329, 63750), gap)
    print("Five-row excess per unit of partial degree:", gap)


def section(caps, degree):
    return [e for e in product(*(range(v+1) for v in caps)) if sum(e) == degree]


def det(rows):
    """Exact fraction-free determinant with row pivoting."""
    a = [row.copy() for row in rows]
    n = len(a)
    if not n:
        return 1
    prev = sign = 1
    for i in range(n-1):
        pivot = next((j for j in range(i, n) if a[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            sign *= -1
        v = a[i][i]
        for j in range(i+1, n):
            f = a[j][i]
            for k in range(i+1, n):
                quo, remainder = divmod(v*a[j][k] - f*a[i][k], prev)
                check(remainder == 0, ("Bareiss", i, j, k))
                a[j][k] = quo
        prev = v
    return sign * a[-1][-1]


def append_independent(basis, row, order, prime):
    """Track a certified nonzero minor modulo a small prime."""
    row = [x % prime for x in row]
    for i, v in basis.items():
        if row[i]:
            row = [(x - row[i]*y) % prime for x, y in zip(row, v)]
    pivot = next((i for i in order if row[i]), None)
    if pivot is None:
        return False
    scale = pow(row[pivot], -1, prime)
    basis[pivot] = [x*scale % prime for x in row]
    return True


def dot_at(poly, point):
    return sum(c*prod(v**a for v, a in zip(point, ex)) for ex, c in poly.items())


def reciprocal(poly):
    m = tuple(map(max, zip(*poly)))
    return {tuple(a-b for a, b in zip(m, e)): c for e, c in poly.items()}


def derivative(poly, slot):
    output = {}
    for ex, c in poly.items():
        if ex[slot]:
            e = list(ex)
            e[slot] -= 1
            output[tuple(e)] = ex[slot]*c
    return output


def content(poly, point, q):
    """Expand F(t+qZ) exactly and retain only prime factors of q."""
    terms = Counter()
    for ex, coeff in poly.items():
        for power in product(*(range(a+1) for a in ex)):
            terms[power] += (coeff * q**sum(power) *
                             prod(comb(a, b)*t**(a-b)
                                  for a, b, t in zip(ex, power, point)))
    return gcd(q**max(map(sum, poly)), *(Q(v).numerator for v in terms.values()))


def tau(size):
    deg, value = 0, 0
    while size:
        taken = min(deg + 1, size)
        size -= taken
        value += taken*deg
        deg += 1
    return value


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def unit(value, modulus):
    return gcd(value.numerator * value.denominator, modulus) == 1


def point_trials(poly, q, p0, j, p1):
    """Solve F=0 in t4, then apply a variable rational projective scale."""
    rng = Random(17027)
    fourth_deriv = derivative(poly, 3)
    for _ in range(5000):
        x, y = (p0**j * (p1*rng.randint(-32, 32)+rng.randrange(3))
                for _ in range(2))
        point = (Q(1), Q(1+q*(1+q*x)), Q(1+q*(1+q*y)), Q(0))
        a, b = dot_at(poly, point), dot_at(fourth_deriv, point)
        if not b:
            continue
        t4 = -a/b
        point = point[:3] + (t4,)
        if not (all(unit(t, q*p0*p1) for t in point)
                and unit(b, p0*p1)
                and all(residue(t, q) == 1 for t in point)):
            continue
        scalar = Q(rng.choice([-1, 1]) * rng.choice([1, 17, 19]), rng.choice([23, 29]))
        yield tuple(t*scalar for t in point)


def inspect_surface(poly, name, q, k, j):
    p0, p1 = 11, 13
    m = tuple(map(max, zip(*poly)))
    f = sum(next(iter(poly)))
    caps = (k,)*4
    check(m[-1] == 1 and gcd(*poly.values()) == 1, ("input", name))
    section_full = section(caps, 2*k)
    section_low = section(tuple(k-x for x in m), 2*k-f)
    r0, rank, t_index, _ = shift(caps, 2*k, m, f)
    check((len(section_full), len(section_low)) == (rank+r0, r0), "ranks")
    kernel = [[poly.get(tuple(a-b for a, b in zip(e, shift_e)), 0)
               for e in section_full] for shift_e in section_low]
    width = len(section_full)
    pivot_sets, rows, samples = [], [], []
    bases = [{}, {}]
    for t in point_trials(poly, q, p0, j, p1):
        row = [prod(x.numerator**i * x.denominator**(k-i) for x, i in zip(t, e))
               for e in section_full]
        if append_independent(bases[0], row, range(width), 1009):
            rows.append(row)
            samples.append(t)
            if len(rows) == rank:
                break
    check(len(rows) == rank, (name, "rank", len(rows), rank))
    for row in rows:
        check(all(sum(x*y for x, y in zip(row, v)) == 0 for v in kernel),
              (name, "kernel"))
        append_independent(bases[1], row, range(width-1, -1, -1), 1013)
    for reduced in bases:
        check(len(reduced) == rank, (name, "pivot rank"))
        pivot_sets.append(sorted(reduced))
    check(pivot_sets[0] != pivot_sets[1], (name, "repeated pivot set"))
    deltas = []
    for selected in pivot_sets:
        other = [j_ for j_ in range(width) if j_ not in selected]
        complementary = abs(det([[row[i] for i in other] for row in kernel]))
        minor = abs(det([[row[i] for i in selected] for row in rows]))
        check(complementary > 0 and minor > 0, (name, "nonzero minors"))
        delta, rem = divmod(minor, complementary)
        check(rem == 0, (name, "integer quotient"))
        deltas.append(delta)
    check(len(set(deltas)) == 1, (name, "common factor"))
    delta = deltas[0]
    content_set = set()
    class0 = set()
    classes1 = Counter()
    for point in samples:
        check(dot_at(poly, point) == 0, (name, "root"))
        divisibility = content(poly, point, q)
        content_set.add(divisibility)
        for i in range(4):
            e = dot_at(derivative(poly, i), point)
            for r, t in enumerate(point):
                e *= Q(t.denominator) ** (m[r]-2*(r == i))
            check(e.denominator == 1 and
                  e.numerator % (divisibility//gcd(divisibility, q)) == 0,
                  (name, "integral derivative", i))
        coords = (point[0]/point[1], point[0]/point[2], point[3]/point[0])
        class0.add(tuple(residue(c, p0**j) for c in coords))
        classes1[tuple(residue(c, p1) for c in coords)] += 1
    expected = q**2 if name == "rank3" else q
    check(content_set == {expected}, (name, "content", content_set))
    check(len(class0) == 1 and len(classes1) > 1, (name, "classes"))
    original, remainder = divmod(q**t_index, expected**r0)
    check(remainder == 0, "index")
    value0 = j*tau(rank)
    value1 = sum(tau(n) for n in classes1.values())
    check(value1 > 0, (name, "other prime cost"))
    required = original * p0**value0 * p1**value1
    check(delta % required == 0, (name, k, "divisibility"))
    a = max(abs(x.numerator) for t in samples for x in t)
    b = max(x.denominator for t in samples for x in t)
    height = max(map(abs, poly.values()))
    check((delta*height**r0)**2 <=
          factorial(rank)**2 * (a*b)**(4*k*rank) * 2**(width+2*sum(m)*r0),
          (name, "real bound"))
    return rank, value0, value1


def surfaces():
    linear = {(1, 0, 0, 0): 1, (0, 1, 0, 0): 1, (0, 0, 1, 0): 1,
              (0, 0, 0, 1): -3}
    rank3 = {(1, 1, 0, 0): 1, (0, 0, 1, 1): 1, (1, 0, 1, 0): 1,
             (0, 1, 0, 1): 1, (1, 0, 0, 1): -2, (0, 1, 1, 0): -2}
    rank4 = {(1, 1, 0, 0): 1, (0, 0, 1, 1): -1}
    square = {(2, 0, 0, 0): 1, (0, 1, 1, 0): 1, (1, 0, 0, 1): -2}
    two_sq = {(2, 0, 0, 0): 1, (0, 2, 0, 0): 1, (0, 0, 1, 1): 1,
              (1, 1, 0, 0): -3}
    cubic = {(2, 0, 1, 0): 1, (0, 2, 0, 1): 1, (1, 1, 1, 0): -2}
    totals = [0, 0, 0, 0]
    for name, poly, q in [
        ("linear", linear, 20), ("linear reciprocal", reciprocal(linear), 20),
        ("rank3", rank3, 20), ("rank4", rank4, 20),
        ("square", square, 35), ("square reciprocal", reciprocal(square), 35),
        ("two squares", two_sq, 20), ("two squares reciprocal", reciprocal(two_sq), 20),
        ("cubic", cubic, 20)
    ]:
        for k, j in ((2, 1), (3, 2)):
            test = inspect_surface(poly, name, q, k, j)
            totals = [a+b for a, b in zip(totals, (1, *test))]
            print(name, "q k j", q, k, j, "rank, costs at 11 and 13", *test)
    print("Surfaces tested, sample rows, total required exponents at 11 and 13:",
          *totals)


def hypothesis_tests():
    """Negative controls with one or more intentionally missing hypotheses."""
    forms = {
        (2, 0, 0, 0): 4, (1, 1, 0, 0): -5, (1, 0, 1, 0): -3,
        (0, 1, 1, 0): 4, (0, 1, 0, 1): 1, (0, 0, 1, 1): -1
    }
    check(det([[0, 4, 1], [4, 0, -1], [1, -1, 0]]) == -8, "rank three")
    for p in (17, 29, 41, 97, 1009):
        nums = (30*p+1, 30*p+3, 30*p+7, 30*p+13)
        check(all(gcd(x, y) == 1 for i, x in enumerate(nums) for y in nums[i+1:]),
              (p, "numerator separation"))
        sample = tuple(Q(x, p) for x in nums)
        check(all(x.denominator == p for x in sample), (p, "denominators"))
        check(dot_at(forms, sample) == 0, (p, "root"))
        check(max(map(abs, forms.values())) == 5 < p, "constant height")
    equation = {(1, 1, 0, 0): 1, (0, 0, 1, 1): -1}
    for q in (8, 12, 15, 35, 60):
        t = (Q(1, q+1), Q(1), Q(1), Q(1))
        value = dot_at(equation, t)
        check(value and residue(value, q) == 0, (q, "congruence only"))
        e = dot_at(derivative(equation, 0), t) / (q+1)
        check(e == Q(1, q+1) and e.denominator > 1, (q, "nonintegral"))
    print("Negative controls: five repeated-denominator roots, five congruences only")


if __name__ == "__main__":
    margins()
    shifted_tests()
    surfaces()
    hypothesis_tests()

