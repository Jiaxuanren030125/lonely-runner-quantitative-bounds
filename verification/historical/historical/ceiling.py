"""Four-slot degree sections with one auxiliary ratio. Exact finite tests."""
from fractions import Fraction as F
from itertools import product


if not __debug__:
    raise RuntimeError("Verification needs assertions. Omit -O and -OO.")


def profile(k, l):
    values = [0] * (k+l+1)
    for x, y in product(range(k+1), range(l+1)):
        values[x+y] += 1
    return values


def exact():
    cap = 12
    pairs = {x: profile(*x) for x in product(range(cap+1), repeat=2)}
    totals = 0
    for (k, l), u in pairs.items():
        for (m, n), v in pairs.items():
            K = k+l+m+n
            R, B = [0]*(K+1), [0]*(K+1)
            for i, p in enumerate(u):
                for j, q in enumerate(v):
                    R[i+j] += p*q
                    B[i+j] += p*(p-1)//2*q
            assert R == R[::-1] and B == B[::-1]
            assert all(row[d] <= row[d+1] for row in (R, B) for d in range(K//2))
            S = [0]
            for r in R:
                S.append(S[-1]+r)
            for z, (r, b) in enumerate(zip(R, B)):
                d = min(z, K-z)
                T = r*d-S[d]
                # Compare (103+sqrt(129))*T with 40*(K*r-b).
                assert T >= 0
                a = 40*(K*r-b) - 103*T
                if K:
                    assert a > 0 and a*a > 129*T*T
                else:
                    assert a == T == 0
                totals += 1
    assert (len(pairs)**2, totals) == (28561, 714025)
    print("Ordered boxes, sections tested over Q(sqrt(129))", len(pairs)**2, totals)


def parity():
    cases = [0]*4
    for a2 in range(2, 61):
        for b2 in range(2, a2+1):
            a, b = F(a2, 2), F(b2, 2)
            ua, ub = F(a2%2, 2), F(b2%2, 2)
            ka, la = int(a+ua-1), int(a-ua-1)
            kb, lb = int(b+ub-1), int(b-ub-1)
            u, v = profile(ka, la), profile(kb, lb)
            K = ka+la+kb+lb
            z = K//2
            Pb = (kb+1)*(lb+1)
            x = [F(z-j)-F(ka+la, 2) for j in range(len(v))]
            D = sum(w*abs(t) for w, t in zip(v, x))/Pb-b/3
            E = sum(w*(t*t) for w, t in zip(v, x))/Pb-b*b/6
            e = a*a-(ka+1)*(la+1)
            slot = 2*(a2%2)+b2%2
            cases[slot] += 1
            assert (D, E, e) == [
                (-1/(3*b), -F(1, 6), 0),
                (0, F(1, 8), 0),
                (1/(6*b), F(1, 12), F(1, 4)),
                (0, -F(1, 8), F(1, 4)),
            ][slot]
            R = sum(u[z-j]*v[j] for j in range(len(v)))
            B = sum(u[z-j]*(u[z-j]-1)//2*v[j] for j in range(len(v)))
            T = ((K+1)*R-sum(u)*sum(v))//2
            for Q in (F(17, 6), F(3)):
                g = 3-Q
                t = b/a
                main = a*a/6 * (t*(4-3*t)-g*(6+8*t-4*t*t))
                cost = -(3*Q-7)*(a-b/3-D) - (2*(Q-2)*(a+b)+2*a)*D + E + Q*e
                assert 2*(Q*T+B-K*R)/Pb == main + cost
                if K:
                    assert cost < 0, (a, b, Q, cost)
    assert cases == [465, 435, 435, 435]
    print("Balanced cases (integer or half-integer in each pair)", *cases)


if __name__ == "__main__":
    exact()
    parity()
