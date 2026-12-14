"""Exact small-prime check for A/dyadic, and the half-size grid variant."""
from math import isqrt

assert __debug__


def odd_part(n):
    return n // (n & -n)


def primes_below(bound):
    for p in range(5, bound, 2):
        if all(p % d for d in range(3, isqrt(p)+1, 2)):
            yield p


def breaks(p, h):
    assert 4 <= h < p and h & (h-1) == 0
    if h < 8:
        return False
    for b in range(1, h//2, 2):
        x = b * (h-b) * (h//2-b) * (h//2+b)
        assert x % p
        if pow(x, (p-1)//2, p) == p-1:
            return True
    return False


def first(p, top):
    for j in range(2, top.bit_length()):
        h = 1 << j
        w = odd_part(p-1)
        y = sum((1 if b % 4 == 1 else -1)*pow(b, w, p)
                for b in range(1, h, 2)) % p
        if y:
            return h, w, y
    return None


def run():
    P = list(primes_below(65536))
    assert len(P) == 6540
    base, half = {}, {}
    for p in P:
        H = 1 << (p.bit_length()-1)
        if p < 10000 and not breaks(p, H):
            base[p] = first(p, H)
        if p >= 19 and not breaks(p, H//2):
            half[p] = first(p, H//2)
    assert len([p for p in P if p < 10000]) == 1227
    assert base == {5:(4,1,3), 7:(4,3,2), 13:(8,3,3), 23:(16,11,4)}
    assert half == {23:None,53:(4,13,24),59:None,127:(4,63,2),181:(8,45,163)}
    for p,h,b in [(23,8,1),(59,16,3)]:
        assert pow(b*(h-b),(p-1)//2,p) == p-1
    print("H, 1227 primes p from 5 through 9999:", base)
    print("H/2, 19 <= p < 65536:", half)


if __name__ == "__main__":
    run()
