"""Controls for blockers, adaptive image guesses, and changing true sets."""
from collections import Counter
from itertools import combinations, product

from exchange import bits, choose, sets


def value(f, x):
    return any(term & x == term for term in f)


def blocker(f, x, forced=0):
    # Fresh bits read from x. First zero retires the chosen term.
    good, bad = forced, 0
    for term in f:
        if term & bad:
            continue
        for bit in bits(term & ~good):
            if x & bit:
                good |= bit
            else:
                bad |= bit
                break
        else:
            return None
    return bad


def controls():
    stats = Counter()
    cube = 31
    terms = [0]+list(bits(cube))+list(choose(cube, 2))
    raw = [f for size in range(4) for f in combinations(terms, size)]
    for f in raw:
        for forced in sets(cube):
            tail = Counter()
            for x in sets(cube):
                zero = blocker(f, x, forced)
                assert (zero is None) == value(f, x | forced)
                stats["trees"] += 1
                if zero is None:
                    continue
                assert zero & (x | forced) == 0 and not value(f, cube ^ zero)
                stats["blockers"] += 1
                for s in range(1, zero.bit_count()+1):
                    tail[s] += 1
            for s in range(1, 4):
                assert tail[s]*4**s <= 32*3**s
                stats["tails"] += 1
    return stats


def guess(clauses, base, hidden):
    # The search tree depends only on base and clauses. A successful
    # hidden set selects a path by supplying one hit per false clause.
    selected = 0
    while True:
        for f in clauses:
            if not value(f, base | selected):
                z = blocker(f, base, selected)
                assert z is not None
                assert z & (base | selected) == 0
                hits = z & hidden
                assert hits
                selected |= hits & -hits
                break
        else:
            return selected


def mixed():
    stats = Counter()
    cube = 63
    raw = [(), (1, 2), (3, 6, 12), (12, 24, 48), (9, 18, 36), (16, 32)]
    # One mixed clause per raw function, with a masked clip of length one.
    # A pair of branches may use the same data or opposite masks.
    for omit in [0]+list(bits(cube)):
        slack = int(bool(omit))
        d = 1
        gain = d+2*slack+1
        for base in sets(cube):
            for hidden in sets(cube ^ base):
                x = base | hidden
                for add in choose(cube ^ x, gain):
                    if not hidden:
                        continue
                    for shift in (0, 1):
                        # Lower endpoints and arbitrary values inside the band.
                        rows = [(f, (j+shift) % 7, bool((j+shift) % 2))
                                for j, f in enumerate(raw)]
                        ceiling = (base & ~omit).bit_count()+hidden.bit_count()
                        wt = (x & ~omit).bit_count()
                        active = [(f, a) for f, a, yes in rows
                                  if value(f, x) or wt >= a+d or (wt == a and yes)]
                        required = [f for f, a in active if a > ceiling]
                        cert = guess(required, base, hidden)
                        assert cert & hidden == cert
                        assert all(value(f, base | cert) for f in required)
                        stats["branches"] += 1
                        if cert == hidden:
                            stats["full"] += 1
                        for v in bits(hidden ^ cert):
                            y = (x ^ v) | add
                            for f, a in active:
                                assert value(f, y) or (y & ~omit).bit_count() >= a+d
                                stats["survival"] += 1
    assert stats["survival"] and stats["full"]
    return stats


def progress():
    stats = Counter()
    for i, j, top, h in product(range(4), range(4), range(4), (0, 1)):
        if j > top:
            continue
        even = j >= i
        level = j != i or h
        lower = 2*j+h >= 2*i-1
        odd = 2*j+h >= 2*i+1
        assert (even and level) == odd
        if lower and level and j < i:
            assert j+1 == i and h
            stats["lower_fails"] += 1
        if odd:
            assert j > i or (j == i and h)
            assert top > i or (top == j == i and h)
            stats["success"] += 1
    for t in range(9):
        for path in product(range(3), repeat=t):
            k = 8
            remaining = k
            rank = 0
            for jump in path:
                if jump:
                    rank += jump
                else:
                    remaining -= 1
            assert rank+k >= t+remaining
            stats["paths"] += 1
    assert stats["lower_fails"]
    return stats


if __name__ == "__main__":
    for test in (controls, mixed, progress):
        print(test())
