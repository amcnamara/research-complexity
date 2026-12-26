"""Exhaustive finite checks of the additions argument, using truth tables."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial


def bits(n, pairs):
    return sum(1 << (n*i + j) for i, j in pairs)


def truth(n):
    perms = {p: bits(n, enumerate(p)) for p in permutations(range(n))}
    good = [tuple(p for p, y in perms.items() if x & y == y)
            for x in range(1 << (n*n))]
    return perms, good


def bottom(n, good):
    stars = [[(i, j) for j in range(n)] for i in range(n)]
    stars += [[(i, j) for i in range(n)] for j in range(n)]
    trials = 0
    tight = 0
    for a in range(1, n):
        if 2*a <= n:
            masks = [[bits(n, s[:a]), bits(n, s[a:2*a])] for s in stars]
        else:
            masks = [[bits(n, (s[:i]+s[i+1:])[:a]) for i in range(n)]
                     for s in stars]
        # An illegal answer at control zero is masked by the guard.
        test = [y.bit_count() >= n+a and bool(perms) for y, perms in enumerate(good)]
        for x, perms in enumerate(good):
            passed = sum(any(test[x | d] for d in ds) for ds in masks)
            if perms:
                assert passed == 2*n
            else:
                assert passed <= n+1 < 2*n
                tight += passed == n+1
            trials += 1
    assert Fraction(8, 14)**2 <= Fraction(1, 3)  # Worst n >= 7.
    return trials, tight


def maj(a, b, c):
    return a+b+c >= 2


def tests(n, perms, good):
    """Both deficiency choices, directed simulation, exact adverse traces."""
    full = (1 << (n*n))-1
    count = [0, 0, 0]
    raw = 0
    for loss in (1, 2):
        for k in range(loss, n+1):
            for rows in combinations(range(n), k):
                for cols in combinations(range(n), n+loss-k):
                    hole = bits(n, product(rows, cols))
                    x = full ^ hole
                    assert not good[x]
                    for i, j in product(rows, cols):
                        y = x | (1 << (n*i+j))
                        assert bool(good[y]) == (loss == 1)
                        count[loss] += 1
                        for threshold in range(n+2, n*n+1):
                            g = y.bit_count() >= threshold
                            for z in (0, 1):
                                h = maj(g, bool(good[y]), z)
                                if loss == 2:
                                    assert h == (z and g)
                                assert h or not z or not g
                                for vanishes in (z and not h, z and not g):
                                    for zh in range(z+1):
                                        for oracle in range(2-int(vanishes)):
                                            assert (zh and oracle) <= h
                                # Least favorable answers, using actual reply zeros.
                                forced_zero = z and not h
                                out = z and not forced_zero
                                second_zero = not h
                                assert (out or not second_zero) == h
                                assert not (h and forced_zero)
                    if loss == 1 and x.bit_count() >= n+2:
                        # Test both sides of the raw-edge rectangles.
                        for y in (x, *perms.values()):
                            for f in range(n*n):
                                data = y if y >> f & 1 else 0
                                h = maj(data.bit_count() >= n+2, bool(good[data]), 1)
                                assert h == (y >> f & 1)
                        raw += sum(bool(p & hole) for p in perms.values())
                        assert all(p & hole for p in perms.values())
    for p in perms.values():
        for e in range(n*n):
            y = p | (1 << e)
            assert len(good[y]) == 1
            for z in (0, 1):
                h = maj(y.bit_count() >= n+2, bool(good[y]), z)
                assert h == z
    return count[1:], raw


def adaptive(x, n):
    """Enable the other diagonal of the upper 2 by 2 block."""
    a = bits(n, [(0, 0), (1, 1)])
    b = bits(n, [(0, 1), (1, 0)])
    return x | (a if x & b == b else 0) | (b if x & a == a else 0)


def planting(n, perms, good):
    # Keep probability 7/8. For every pi, check the full weight of X
    # and the exact fraction losing all changed edges of a fixed witness.
    Y = [adaptive(x, n) for x in range(len(good))]
    totals = {p: 0 for p in perms}
    marked = dict.fromkeys(perms, 0)
    witness = {}
    for p, mask in perms.items():
        for s in good[Y[mask]]:
            if s != p:
                assert p not in witness
                changes = perms[s] & ~mask
                assert changes.bit_count() == 2
                witness[p] = s, changes
    assert len(witness) == 2*factorial(n-2)
    for x, pool in enumerate(good):
        assert (Y[x] & ~x).bit_count() <= 2
        assert all(Y[x] & ~Y[x | (1 << e)] == 0 for e in range(n*n))
        for p in pool:
            weight = 7**(x.bit_count()-n)
            totals[p] += weight
            if p not in witness:
                continue
            s, changes = witness[p]
            if not x & changes:
                marked[p] += weight
                assert not changes & ~(Y[x] & ~x)
                indices = [i for i in range(n) if p[i] != s[i]]
                assert {p[i] for i in indices} == {s[i] for i in indices}
    assert set(totals.values()) == {8**(n*n-n)}
    assert all(marked[p]*8**2 == totals[p] for p in witness)
    return len(witness), len(perms)


def four_switch(n, good):
    """Compare the two descriptions of a legal switch, with multiplicity."""
    orders = list(permutations(range(n), 4))
    switches = 0
    for x, pool in enumerate(good):
        if not pool:
            continue
        adj = [[x >> (n*i+j) & 1 for j in range(n)] for i in range(n)]
        forward, reverse = set(), set()
        for p in pool:
            for i, h, u, v in orders:
                j, c = p[h], p[i]
                if adj[i][j] and adj[h][p[u]] and adj[u][p[v]] and adj[v][c]:
                    t = list(p)
                    t[i], t[h], t[u], t[v] = j, p[u], p[v], c
                    forward.add((p, tuple(t), i, h, u, v))
        for t in pool:
            for i, h, u, v in orders:
                if (adj[h][t[i]] and adj[i][t[v]]
                        and adj[u][t[h]] and adj[v][t[u]]):
                    p = list(t)
                    p[i], p[h], p[u], p[v] = t[v], t[i], t[h], t[u]
                    reverse.add((tuple(p), t, i, h, u, v))
        assert forward == reverse
        switches += len(forward)
    if n == 4:
        assert switches == factorial(4)**2 * 2**8
    return switches


def eight():
    # Dense board missing the diagonal. For two changes, a possible
    # witness uses two diagonal cells and the input exchanges their columns.
    n = 8
    A = range(4)
    pool = [p for p in permutations(range(n)) if all(i != p[i] for i in range(n))]
    covered = {p for p in pool if any(p[i] == j and p[j] == i
                                      for i, j in combinations(A, 2))}
    assert covered
    assert len(covered)*n**2 <= comb(len(A), 2)*2*len(pool)*4**2
    for i, j in permutations(range(n), 2):
        first = [p for p in pool if p[i] == j]
        assert len(first)*n <= 4*len(pool)
        for h in range(n):
            if h != i:
                counts = [0]*n
                for p in first:
                    counts[p[h]] += 1
                assert max(counts)*n <= 4*len(first)
    return len(covered), len(pool)


def main():
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled")
    for n in range(2, 5):
        perms, good = truth(n)
        print("n", n, "bottom (board-gap pairs, tight)", bottom(n, good),
              "deficiencies and raw pairs", tests(n, perms, good),
              "exchange (witnesses, inputs)", planting(n, perms, good),
              "switches", four_switch(n, good))
        if n == 3:
            x = bits(3, product([1, 2], range(3)))
            y = x | 1
            assert not good[x] and maj(y.bit_count() >= 6, bool(good[y]), 0)
            assert maj(y.bit_count() >= 8, bool(good[y]), 1) and y.bit_count() < 8
            # H=1 despite z=0 when a positive reaches the threshold n+1.
            p = next(d for d in perms.values() if d & 1 == 0)
            assert maj((p | 1).bit_count() >= 4, bool(good[p | 1]), 0)
    print("n 8 dense board (covered, total)", eight())


if __name__ == "__main__":
    main()
