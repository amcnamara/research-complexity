"""Finite checks for interfaces.md and bypass.md on small abstract graphs."""
from itertools import combinations, product
from collections import Counter


def subsets(items, bound):
    return [c for k in range(bound + 1) for c in combinations(items, k)]


def stars(mask):
    v = mask
    while True:
        yield v
        if not v:
            break
        v = (v - 1) & mask


def consistency(masks, domains, r, extra=lambda a: True):
    """Entries are sorted tuples of pairs (vertex, bits on global edge indices)."""
    vertices = list(range(len(masks)))
    present = set()
    extend = {}
    for scope in subsets(vertices, r + 1):
        for vals in product(*(domains[i] for i in scope)):
            a = tuple(zip(scope, vals))
            if any((s ^ t) & masks[u] & masks[v]
                   for (u, s), (v, t) in combinations(a, 2)) or not extra(a):
                continue
            if len(a) <= r:
                present.add(a)
            for pair in a:
                b = tuple(x for x in a if x != pair)
                extend.setdefault((b, pair[0]), []).append(subsets(a, r))

    while True:
        old = present
        present = {a for a in old if all(b in old for b in subsets(a, r))
                   and all(any(all(b in old for b in trial)
                               for trial in extend.get((a, v), ()))
                           for v in vertices if v not in dict(a))}
        if present == old:
            return present


def complete_five():
    """The original checks on singletons all pass, even with odd total charge."""
    vs = range(5)
    edges = list(combinations(vs, 2))
    ms = [sum(1 << i for i, e in enumerate(edges) if v in e) for v in vs]
    count = Counter()
    for charge in (0, 1, 3, 7, 15, 31):
        ds = [{s for s in stars(m) if (s.bit_count() ^ (charge >> j)) & 1 == 0}
              for j, m in enumerate(ms)]
        valid = any(all(b & m in d for m, d in zip(ms, ds)) for b in range(1024))
        raw = consistency(ms, ds, 3)
        assert () in raw
        pruned = [{s for s in d if ((i, s),) in raw} for i, d in enumerate(ds)]
        assert pruned == ds
        # Hide each possible vertex in turn. Its four neighbors form one bag.
        for h in vs:
            def cond(a):
                return any(all(not ((t ^ s) & ms[u] & ms[h]) for u, s in a)
                           for t in pruned[h])
            boosted = consistency(ms, ds, 3, cond)
            assert (() in boosted) == valid
            count["yes" if valid else "no"] += 1
            if not valid:
                # Interface tests with one fewer vertex cannot detect this.
                assert all(cond(a) for a in raw)
    return dict(count)


def spaces(m):
    pts = list(stars(m))
    for mask in range(1 << (len(pts) - 1)):
        d = {0} | {p for j, p in enumerate(pts[:-1]) if mask & (1 << j)}
        if all(x ^ y in d for x in d for y in d):
            yield d


def test_slopes():
    # Triangle of auxiliary vertices. Bits 0 and 1 are incoming.
    ms = [1 + 4 + 16, 2 + 4 + 8, 8 + 16]
    count = Counter()
    for ds in product(*(spaces(m) for m in ms)):
        dual = [{b for b in stars(m) if all((b & t).bit_count() % 2 == 0 for t in d)}
                for m, d in zip(ms, ds)]
        raw = consistency(ms, ds, 2)
        slopes = consistency(ms, dual, 2)
        possible = {w & 3 for w in range(32) if all(w & m in d for m, d in zip(ms, ds))}
        for i in (0, 1):
            b = 1 << i
            can = any(((i, t),) in raw and t & b for t in ds[i])
            flagged = not any(((i, t),) in slopes and t & b for t in dual[i])
            assert can == any(w & b for w in possible)
            assert flagged == (b in possible)
            count["free" if flagged else "coupled" if can else "locked"] += 1
    return dict(count)


def test_marker():
    # All raw lists at the marker. A flag per neighbor suffices to decide deletion.
    count = 0
    for ls in range(1 << 16):
        if not ls & (1 << 15):
            continue
        for flags in range(16):
            if (ls & 0x7ffe) or flags:
                continue
            for observed in range(16):
                # The containing-neighbor test had to succeed first.
                possible_before = {t for t in (0, 15) if ls & (1 << t) and not t & observed}
                if not ls & 1:
                    assert not observed or not possible_before
                else:
                    assert 0 in possible_before
                    assert not observed or possible_before == {0}
                count += 1
    return count


if __name__ == "__main__":
    print("K5 conditional", complete_five())
    print("triangle incoming bits", test_slopes())
    print("marker projections", test_marker())
