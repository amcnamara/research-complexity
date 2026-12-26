"""Expand a correction on two deleted labels, including the quadratic cancellation."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb

import coherent as co
from regular import regular


def cyclic(t):
    a, b, c = t
    x = frozenset({(a, b), (b, c), (c, a)})
    return [x, frozenset((j, i) for i, j in x)]


def extend(labels, k, tests, denom):
    """Integer numerator. Keys in tests are ordered (deleted, deleted, retained)."""
    out = Counter({e: denom*w for e, w in co.listing(labels, k).items()})
    for t, weight in tests.items():
        keep = tuple(i for i in labels if i not in t[:2])
        for tri in cyclic(t):
            out[tri] += weight
            for i in keep:
                out[tri | co.star(keep, i)] -= weight
        for e, w in co.listing(keep, k).items():
            out[e] -= weight*w
            for i in t:
                out[e | co.star(t, i)] += weight*w
    return co.compact(out)


def check_list(labels, k, tests, den, out):
    n = len(labels)
    for e in out:
        assert 3 <= len(e) <= n
        assert len(e) == len({frozenset(edge) for edge in e})
        assert co.cycle(e)
    s, p, q = co.signed_counts(n, k)
    u, v, w = co.signed_counts(n-2, k)
    assert len(out) <= s + len(tests)*(2*(n-1)+4*u)
    bound = den*(p+q)+sum(map(abs, tests.values()))*(2*(n-1)+4*(v+w))
    assert sum(map(abs, out.values())) <= bound
    print(n, k, "support", len(out), "mass", Fraction(sum(map(abs, out.values())), den),
          "denominator before reduction", den)


def at_center(labels, k, size):
    tests = {(a, b, 0): 1 for a, b in combinations(labels[1:], 2)}
    r = (size-1)//2
    den = r*(r+1)//2
    out = extend(labels, k, tests, den)
    check_list(labels, k, tests, den, out)
    return out, den


def cases():
    n, k = 9, 3
    labels = tuple(range(n))
    out, den = at_center(labels, k, 9)
    checked = 0
    # For each placement of the top block, test every orientation of size 3.
    for top in combinations(labels, 3):
        tail = tuple(set(labels)-set(top))
        for lower in [co.tournament(tail, 0), co.tournament(tail, 0b110110001101100)]:
            cross = {(a, b) for a in top for b in tail}
            for mask in range(8):
                upper = co.tournament(top, mask)
                x = lower | upper | cross
                assert co.score(out, x) == den*int(len({b for _, b in upper}) == 3)
                checked += 1
    # A singleton winning label, with arbitrary activity in the rest.
    for u in labels:
        tail = tuple(set(labels)-{u})
        x = co.star(labels, u) | co.tournament(tail, 0x1B3BA67)
        assert co.score(out, x) == 0
    # Many different regular tournaments using the same merged list.
    for index, x in enumerate(regular(n), 1):
        assert co.score(out, x) == den
        if index == 500:
            break
    # Two cyclic components outside the first guarantee, regular leader of size 9.
    labels = tuple(range(12))
    out, den = at_center(labels, k, 9)
    for j, x in enumerate(regular(9), 1):
        y = x | {(a, b) for a in range(9) for b in range(9, 12)} | {(9, 10), (10, 11), (11, 9)}
        assert co.score(out, y) == den
        if j == 25:
            break
    print("top rows", checked, "regular", index, "regular above a triangle", j)
    # A deliberate miss if the distinguished label is in the tail.
    top = tuple(range(1, 10))
    x = next(regular(9))
    y = {(a+1, b+1) for a, b in x} | {(a, b) for a in top for b in (0, 10, 11)}
    y |= {(0, 10), (10, 11), (0, 11)}
    assert co.score(out, y) == 0


if __name__ == "__main__":
    co.appendix = co.pinned(co.BASE, "ge-primal/verify.py")["appendix"]
    cases()
