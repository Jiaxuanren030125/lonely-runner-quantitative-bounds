"""Check the small tables and equality examples in the paper.

Run 'python3 -B check_tables.py' to check the rank-three and rank-four
profiles, all three actual speed sets and the three published rank-four
kernels. Supply an optional full rank_five.py stdout file to compare its
summary with the rank-five table. This comparison does not run that census.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from sys import argv

from odd_rank import admissible, metrics, pivots


# Retained matrices, min A, min Phi, max K, equality counts.
LOW = {
    "333":  (11, F(3,8), 0, F(28,3), 1),
    "335":  (49, F(7,16), F(11,48), F(58,7), 0),
    "3333": (61, F(3,16), 0, 20, 2),
    "3335": (645, F(5,16), F(17,16), F(66,5), 0),
    "3355": (4631, F(5,16), F(11,16), F(78,5), 0),
}

# Free-coordinate forms in the canonical column order, up to a common sign.
KERNEL = {
    3: ((2,3),(1,2),(1,1),(-1,0),(0,-1)),
    4: ((1,3),(2,3),(1,2),(1,1),(-1,0),(0,-1)),
}

# Label, retained prefixes, trials, successful trials, min Phi_13, equality.
FIVE = {
    "33333":  (61, 4037, 2890, F(3,16), 0),
    "33335":  (61, 185815, 137627, 0, 2),
    "33355":  (645, 1215717, 977939, F(9,16), 0),
    "33555":  (4631, 9866219, 8549910, F(3,16), 0),
    "35555":  (17684, 45189766, 41124587, F(31,16), 0),
    "55555":  (28315, 90872477, 85587692, F(59,16), 0),
    "33337":  (43, 513227, 324287, F(1,4), 0),
    "33357":  (281, 4564063, 3197285, F(11,8), 0),
    "33557":  (383, 6475963, 4977177, 1, 0),
    "35557":  (16, 41308, 28602, F(13,4), 0),
    "33339":  (3, 2187, 1037, F(61,128), 0),
    "333311": (2, 1458, 682, F(69,128), 0),
    "33377":  (317, 4917469, 4134796, F(35,16), 0),
    "33577":  (549, 8800539, 7657189, F(21,8), 0),
    "33777":  (98, 1435746, 1266058, F(55,16), 0),
}
SCREENED = {"55557", "33359", "33559", "35559", "55559",
            "333511", "335511", "355511", "555511"}


def low():
    for label, expected in LOW.items():
        r = len(label)
        base = F(14, 3) if r == 3 else F(10)
        data = admissible(tuple(map(int, label)))
        vals = []
        eq = 0
        for cols, hist in data.items():
            phi10, k, a = metrics(hist)
            phi = phi10 + (base-10)*a
            vals.append((a, phi, k))
            if not phi:
                eq += 1
                d, rows = pivots(cols)
                assert d == 1 and len(cols) == r+2
                assert all(rows[i][j] == int(i == j) for i in range(r) for j in range(r))
                forms = tuple(row[r:r+2] for row in rows) + ((-1,0),(0,-1))
                assert forms == KERNEL[r]
        masses, tests, ratios = zip(*vals)
        assert (len(vals), min(masses), min(tests), max(ratios), eq) == expected
        if label == "3333":
            assert max(dict(h).get(3,0) for h in data.values()) == 6
    print("Low-rank table and all reduced equality kernels verified.")


def rank(rows):
    rows = [list(map(F, row)) for row in rows]
    i = 0
    for j in range(len(rows[0])):
        k = next((k for k in range(i, len(rows)) if rows[k][j]), None)
        if k is None:
            continue
        rows[i], rows[k] = rows[k], rows[i]
        for k in range(i+1, len(rows)):
            t = rows[k][j]/rows[i][j]
            rows[k] = [a-t*b for a,b in zip(rows[k],rows[i])]
        i += 1
    return i


def annihilators(columns):
    return [x for x in product((-1, 0, 1), repeat=len(columns))
            if all(sum(a*b for a,b in zip(x,y)) == 0 for y in zip(*columns))]


def signed_sums(words):
    count = Counter(sum(map(abs,x)) for x in words)
    a = sum(n*F(-1,2)**s for s,n in count.items())
    b = sum(s*n*F(-1,2)**s for s,n in count.items())
    return count, a, b, -2*b/a


def examples():
    examples = (
        ((1,4,5,6,9), {0:1,3:6,4:2}, F(3,8), F(-7,4), F(28,3)),
        ((1,3,4,7,10,11), {0:1,3:10,4:6,6:4}, F(3,16), F(-15,8), 20),
        ((1,3,4,5,7,11), {0:1,3:8,4:6,5:6}, F(3,16), F(-39,16), 26),
    )
    for d, (v,h,a,b,k) in enumerate(examples, 3):
        words = annihilators([(q,) for q in v])
        assert rank(words) == rank(x for x in words if sum(x)%2) == d
        assert signed_sums(words) == (h,a,b,k)
        print("actual speeds", v, "rank", d, "K", k)
    # The form sets in Section 1 of the cited note on deep points.
    for g, pair, expected in (
            (48, ((2,-1),(1,-2)), 20),
            (55, ((1,2),(1,-2)), 17),
            (133, ((3,-1),(1,-3)), F(78,5))):
        forms = ((1,0),(0,1),(1,1),(1,-1)) + pair
        k = signed_sums(annihilators(forms))[-1]
        assert k == expected
        print("published form set", g, "K", k)


def compare(path):
    rows = {}
    skip = set()
    for line in Path(path).read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("scan "):
            t = line.split()
            assert t[1] not in rows
            rows[t[1]] = (int(t[3]), int(t[5]), int(t[7]), F(t[11]), int(t[13]))
        elif line.endswith("all prefixes safe by estimate"):
            skip.add(line.split()[0])
    assert rows == FIVE and skip == SCREENED
    assert sum(t[1] for t in rows.values()) == 174085991
    assert sum(t[2] for t in rows.values()) == 157967758
    assert sum(t[4] for t in rows.values()) == 2
    print("Rank-five stdout summary matches the paper. Census not run here.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    low()
    examples()
    for name in argv[1:]:
        compare(name)
