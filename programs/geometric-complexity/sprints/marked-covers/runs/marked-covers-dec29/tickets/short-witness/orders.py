"""Remove one prime factor of the exact period at a time. No large twist expansion."""

from math import lcm

from blocks import cycles, data, inv, mul, perm, power, route
from witness import transitive


def orders(k):
    """Return the greatest required full-twist order at each prime."""
    for p in range(2, k+1):
        if any(p % i == 0 for i in range(2, p)):
            continue
        r = p
        while r*p <= (k-2 if p == 2 else k):
            r *= p
        yield p, r


def select(k, P):
    assert k >= 5 and P > 0 and P % 2 == 0
    # Prefer an odd order. The only remaining exceptional case is (5,2).
    missing = [r for _, r in orders(k) if (P//2) % r]
    return missing[-1] if missing else None


def path_case():
    """The small case where the obstruction is a longitude change only."""
    from itertools import permutations
    ops = data["ops"]
    a = ops["A"]
    involutions = [g for g in permutations(range(5))
                   if inv(g) == g and len(cycles(g)) == 3]
    assert len(involutions) == 15
    for d, expected in [(60, 0), (90, 8)]:
        literal = ops["expand"](ops["six"](d, 3, 5))
        assert len(literal) == 22 + d
        count = 0
        for b in involutions:
            for c in involutions:
                top = ops["pairs"](a, b, c)
                output = ops["trace"](top, literal)
                if output and mul(a, power(output[3], 15)) == perm(5):
                    assert transitive(top)
                    count += 1
        assert count == expected
        print("six-plat slot and surviving tables at fixed first meridian:", d, count)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    path_case()
    total = 0
    for k in list(range(5, 14)) + [18, 25, 27, 34]:
        F = 2*lcm(*(r for _, r in orders(k)))
        E = lcm(*range(1, k+1))
        assert F == (E if k - (1 << (k.bit_length()-1)) <= 1 else 2*E)
        assert select(k, F) is None
        for p, r in orders(k):
            P = F//p
            assert select(k, P) == r
            if r == 2:
                assert k == 5 and P == 30
                continue
            if k > 13 and r not in (16, 25, 27, 32):
                continue
            _, w, raw = route(k, r, P, audit=True)
            if k > 13:
                print("degree, order, P, reduced, raw:", k, r, P, len(w), raw)
            total += 1
    print("isolated missing factors tested by simultaneous braid replay:", total)
