"""Finite arithmetic and mask checks. No lifting premise is inferred here."""

from itertools import product
from math import prod
from random import Random


def grid(sides):
    return product(*(range(n) for n in sides))


def under(u, v):
    return all(a <= b for a, b in zip(u, v))


def gates():
    comparisons = shared = 0
    for sides in ((7, 5), (3, 3, 4), (2, 2, 2, 4)):
        cells = list(grid(sides))
        base = {u: (sum(u[:-1]) % 2, u[-1]) for u in cells}
        shared += len(set(base.values()))
        assert len(set(base.values())) < len(cells)
        for v in cells:
            for answer in (0, 1):
                for other in (0, 1):
                    # All mismatched simulations can return either bit.
                    A, B = set(), set()
                    for u in cells:
                        if not under(u, v):
                            continue
                        gt = any(s < t for s, t in zip(u, v))
                        test = answer if base[u] == base[v] else other
                        if gt:
                            B.add(u)
                        if gt or test:
                            A.add(u)
                    assert B <= A
                    assert A - B == ({v} if answer else set())
                    assert len(B) + 1 == prod(t + 1 for t in v)
                    for w in cells:
                        if w != v and under(v, w):
                            # Every true upper is now a veto, even on answer zero.
                            assert all(under(u, w) and u != w for u in A)
                            comparisons += 1
        assert len(cells) - 1 >= 16  # last unit hit fails at M=16
    return comparisons, shared


def weights():
    volume = 0
    for k in range(2, 5):
        d = k - 1
        H = 83
        M = max(8, 4**d)*H
        for l in (8*k, 12*k, 16*k):
            for linear in (False, True):
                numerator, den = (M*l**k, H*(8*k)**k) if linear else (M, 4*H)
                q = 0
                while (q+1)**d * den <= numerator:
                    q += 1
                assert 1 <= q
                if linear:
                    assert l <= 2*k*min(q, H)
                sides = (q,)*d + (H,)
                den_tau = 2*k*H*q
                mult = {
                    u: 2 << ((l*(sum(u[:-1])*H + u[-1]*q)) // den_tau if linear else 0)
                    for u in grid(sides)
                }
                total = sum(mult.values())
                assert 2*total <= M * ((1 << (l//2)) if linear else 1)
                prefix = mult.copy()
                for i in range(k):
                    for u in grid(sides):
                        if u[i]:
                            left = u[:i] + (u[i]-1,) + u[i+1:]
                            prefix[u] += prefix[left]
                assert prefix[tuple(n-1 for n in sides)] == total
                for u, w in mult.items():
                    b = prefix[u] - w
                    assert w >= 1 + b // M
                    if not linear:
                        assert 8*(w-1)*M*M >= b*b
                volume += len(mult)
    return volume


def bad_boxes():
    """Check the greedy cover of poor endpoints with integer rounding."""
    rng = Random(117)
    checked = 0
    for sides in ((19, 17), (31, 21), (17, 19, 16)):
        points = list(grid(sides))
        ends = list(product(*(range((n+1)//2, n) for n in sides)))
        witnesses = []
        for j in (1, 2, 3):
            for e in ends:
                ranges = [range(t - (n >> j), t - (n >> (j+1)))
                          for n, t in zip(sides, e)]
                assert all(len(r) * 2**(j+2) >= n for r, n in zip(ranges, sides))
                witnesses.append((e, ranges, set(product(*ranges))))
        for rate in (0, 1, 8, 20, 50, 100):
            bad = {u for u in points if rng.randrange(100) < rate}
            poor, used, expanded = set(), set(), []
            for e, ranges, box in witnesses:
                if 2*len(bad & box) <= len(box):
                    continue
                poor.add(e)
                if box.isdisjoint(used):
                    used |= box
                    expanded.append([range(r.start-4*len(r), r.stop+4*len(r))
                                     for r in ranges])
            assert len(used) <= 2*len(bad)
            assert all(any(all(t in r for t, r in zip(e, rect))
                           for rect in expanded) for e in poor)
            assert len(poor) <= 2*9**len(sides)*len(bad)
            checked += len(ends)
    return checked


def sweep():
    """Exhaust all subset supports touching at most one cell per vertical line."""
    sides = (3, 2, 3)
    cells = list(grid(sides))
    cnt = 0
    for choice in product(range(-1, sides[-1]), repeat=prod(sides[:-1])):
        hit = {u+(i,) for u, i in zip(grid(sides[:-1]), choice) if i != -1}
        for top in cells:
            upper = any(under(x, top) for x in hit)
            assert sum(under(x, top) for x in hit) <= len(hit)*upper
            cnt += 1
    return cnt


if __name__ == "__main__":
    print("guard comparisons and distinct shared tests", gates())
    print("weighted cells", weights())
    print("endpoint checks", bad_boxes())
    print("slot and top comparisons", sweep())
