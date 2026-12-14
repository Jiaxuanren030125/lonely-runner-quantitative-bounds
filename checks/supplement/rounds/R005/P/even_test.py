"""Dyadic even character test for mixed critical split."""
from math import isqrt
from collections import Counter
from sys import argv

assert __debug__


def prime_list(limit):
    B = bytearray(b'\x01')*(limit+1)
    for i in range(2, isqrt(limit)+1):
        if B[i]:
            B[i*i::i] = bytes(1+(limit-i*i)//i)
    for p in range(19, limit+1, 2):
        if B[p]:
            yield p


def rough_order(p):
    w = (p-1)//((p-1) & (1-p))
    b = pow(3, w, p)
    r = 0
    while b != 1:
        b = b*b % p
        r += 1
    return r, w


def first(p, w, r):
    m = w << (r-1)
    assert pow(3, m, p) == p-1
    lo = 5
    h = 8
    while h < p:
        y = sum(pow(b, m, p) for b in range(lo, h, 2))
        if y % p:
            return h
        lo = h+1
        h += h
    return 0


def run(limit):
    hist, rem = Counter(), []
    for p in prime_list(limit):
        if p % 4 == 3:
            hist[0] += 1
            continue
        r, w = rough_order(p)
        if r < 2:
            hist[0] += 1
            continue
        h = first(p, w, r)
        if not h:
            rem.append(p)
        else:
            hist[h] += 1
    print(limit, "excluded by stage", sorted(hist.items()))
    print("survivors", len(rem), rem[:100])


if __name__ == "__main__":
    run(int(argv[1]) if len(argv) >= 2 else 10**6)
