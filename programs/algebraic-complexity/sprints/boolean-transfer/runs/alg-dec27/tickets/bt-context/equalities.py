"""Finite checks of the equality variant. No search over Boolean functions."""
from collections import Counter
from functools import cache
from itertools import combinations

from replay import Example, bits, subsets


def pairings(n):
    assert n >= 3 and n % 2
    matches = [[(1 << i, 1 << n)] +
               [(1 << ((i-j) % n), 1 << ((i+j) % n)) for j in range(1, n//2+1)]
               for i in range(n)]
    assert all(sum(a+b for a, b in edges) == (1 << (n+1))-1 for edges in matches)
    assert len({a+b for edges in matches for a, b in edges}) == n*(n+1)//2
    return matches


def components(edges, mask):
    parts = list(bits(mask))
    for a, b in edges:
        if a & mask and b & mask:
            left = next(x for x in parts if x & a)
            right = next(x for x in parts if x & b)
            if left != right:
                parts.remove(left)
                parts.remove(right)
                parts.append(left | right)
    return len(parts)


def profile(edges, mask, value):
    # None is the zero function. Otherwise the remaining free-free
    # equalities are fixed by the matching and mask. Record just the
    # free endpoints forced to one, the other crossing bits being zero.
    forced = 0
    for a, b in edges:
        if a & mask and b & mask:
            if bool(a & value) != bool(b & value):
                return None
        elif a & value:
            forced |= b
        elif b & value:
            forced |= a
    return forced


def check(n):
    matches = pairings(n)
    whole = (1 << (n+1))-1
    pairs = list(combinations(range(n), 2))
    cycles = max(components(matches[i]+matches[j], whole) for i, j in pairs)
    assert cycles == (2 if n == 9 else 1)
    width = {}
    peak = 0
    for mask in subsets(whole):
        cuts = [sum(bool(a & mask) != bool(b & mask) for a, b in edges)
                for edges in matches]
        width[mask] = max(cuts)
        # Per surviving pair, check the exact number of allowed assignments
        # and the cycle correction, independently of which order is used.
        survivors = Counter()
        rows = set()
        for value in subsets(mask):
            row = tuple(profile(edges, mask, value) for edges in matches)
            rows.add(row)
            alive = [i for i, item in enumerate(row) if item is not None]
            survivors.update(combinations(alive, 2))
        for i, j in pairs:
            count = components(matches[i]+matches[j], mask)
            assert survivors[i, j] == 1 << count
            assert count <= (cuts[i]+cuts[j])//2 + cycles
        assert len(rows) <= 1 + n*(1 << width[mask]) + len(pairs)*(1 << (width[mask]+cycles))
        peak = max(peak, len(rows))
        # With fixed vertices zero, each free edge isolates its matching.
        free = whole ^ mask
        touched = {i for i, edges in enumerate(matches)
                   if any(a & free and b & free for a, b in edges)}
        assert len(touched) >= free.bit_count()-1

    @cache
    def best(mask):
        if not mask:
            return 0
        return max(width[mask], min(best(mask ^ i) for i in bits(mask)))

    w = best(whole)
    assert 4*n*w >= (n+1)**2
    print(f"n={n} w={w} c={cycles} max_profiles={peak} partial_assignments={3**(n+1)}")
    return w


def check_dag(n, w):
    g = Example(3*n+2)
    x, y, z, t = g.x[:n], g.x[n:2*n], g.x[2*n:-1], g.x[-1]
    h = None
    for i, edges in enumerate(pairings(n)):
        p = None
        for a, b in edges:
            term = g.gate("+", g.one, g.gate("+", z[a.bit_length()-1], z[b.bit_length()-1]))
            p = term if p is None else g.gate("*", p, term)
        term = g.gate("*", p, g.gate("+", x[i], y[i]))
        h = term if h is None else g.gate("+", h, term)

    def update(bank):
        u, v = h, g.gate("*", t, h)
        for i, b in enumerate(bank):
            u = g.gate("+", u, g.gate("*", b, v))
            if i < n-1:
                v = g.gate("+", v, g.gate("*", b, u))
        return u

    left, right = update(x), update(y)
    root = g.gate("+", left, right)
    rows = {g.row(h, s, v) for s in g.contexts()[h] for v in subsets(s)}
    assert len(rows) == 2*3**n-1
    mask = (1 << n)-1
    q, rank, gates, cost = g.compile({left: mask, right: mask << n})
    print(f"n={n} basis states={q} rank={rank} gates={gates} charge={cost}")
    if n == 3:
        peak, states = g.min_peak_rows(root)
        assert peak >= 2**w-1
        print("best peak non-input rows", peak, "states", states)


if __name__ == "__main__":
    for size in (3, 5, 7, 9):
        optimum = check(size)
        if size <= 5:
            check_dag(size, optimum)
