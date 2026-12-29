"""Exhaustive mask and grouped-choice checks on a six-vertex example."""
from itertools import product

n = 6
vertices = set(range(n))
backbone = list(product(range(3), range(3, 6)))
reserved = [(1, 2), (4, 5)]
edges = backbone + reserved
allmask = (1 << len(edges)) - 1
inc = [sum(1 << i for i, e in enumerate(edges) if u in e) for u in range(n)]


def giant(ss):
    left = vertices - ss
    while left:
        seen = {left.pop()}
        old = set()
        while old != seen:
            old = seen.copy()
            for u, v in backbone:
                if {u, v}.isdisjoint(ss) and (u in seen or v in seen):
                    seen.update((u, v))
        if len(seen) > n // 2:
            return seen
        left -= seen
    return set()


def parity(w):
    return w.bit_count() & 1


def check(selected):
    active = (1 << len(backbone))-1 | selected
    defects = {i: [] for i in vertices}
    for w in range(allmask + 1):
        bad = [u for u in vertices if parity(inc[u] & active & w) != int(u == 0)]
        assert bad
        if len(bad) == 1:
            defects[bad[0]].append(w)
    cases = rejected = hits = 0
    for ss in [set(), *({i} for i in vertices)]:
        g = giant(ss)
        stable = {i for i in g if all(i in giant(ss | {j}) for j in vertices - {i})}
        robust = sum(1 << (j + len(backbone)) for j, e in enumerate(reserved) if set(e) <= stable)
        if not robust:
            continue
        observed = 0
        for u in ss:
            observed |= inc[u]
        for a in {w & observed for i in g for w in defects[i]}:
            ds = []
            for u in range(n):
                candidates = [{w & inc[u] for w in defects[i] if w & observed == a}
                              for i in giant(ss | {u})]
                assert candidates and candidates[0] and all(d == candidates[0] for d in candidates)
                ds.append(candidates[0])
            # Form every attainable sum of the independent star choices.
            sums = {0}
            for d in ds:
                sums = {x ^ y for x, y in product(sums, d)}
            assert len(sums) & (len(sums)-1) == 0
            base = next(iter(sums))
            assert {x ^ y ^ base for x, y in product(sums, sums)} == sums
            assert all(parity(active & x) == 1 for x in sums)
            for mask in range(allmask+1):
                cases += 1
                if not any(parity(mask & x) == 0 for x in sums):
                    rejected += 1
                    assert (mask ^ selected) & robust == 0
                elif (mask ^ selected) & robust:
                    hits += 1
            # Requiring both ends of the reserved chords to agree
            # lets the backbone mask alone reject all these choices.
            assert all(parity(x & ((1 << len(backbone))-1)) == 1
                       for x in sums if not x >> len(backbone))
    return cases, rejected, hits


if __name__ == "__main__":
    values = [check(i << len(backbone)) for i in range(4)]
    print("mask cases, rejected, mismatched passes", [sum(row) for row in zip(*values)])
