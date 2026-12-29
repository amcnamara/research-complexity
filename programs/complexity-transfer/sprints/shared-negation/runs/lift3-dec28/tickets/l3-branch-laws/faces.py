"""Finite controls for the core cut, forbidden fixes and shared levels."""

from itertools import combinations, product
from random import Random

rng = Random(711)
k4 = tuple(combinations(range(4), 2))


def analyze(edges, block, permissions, h):
    # One product of allowed bits per star. Each crossing has equal projections.
    if 0 in permissions:
        return None
    vertices = set(block)
    amb = [(i, block[u], block[v]) for i, (u, v) in enumerate(edges)
           if permissions[i] == 3 and block[u] != block[v]]
    parts = [set(p) for k in range(1, h+1) for p in combinations(vertices, k)
             if sum(block.count(a) for a in p) <= h]
    live = vertices.copy()
    while live:
        cut = [(u, v) for _, u, v in amb if u in live and v in live]
        gone = set().union(*(p & live for p in parts
                             if sum((u in p) != (v in p) for u, v in cut) <= 1))
        if not gone:
            break
        live -= gone
    inc = [(i, a) for i, u, v in amb if u in live and v in live for a in (u, v)]
    terminals = {(i, a) for i, a in inc if sum(b == a for _, b in inc) >= 3}
    return terminals


def controls(x, kind):
    if kind == 0:
        return x
    if kind == 1:
        return tuple(y & 1 for y in x)
    if kind == 2:  # permission for 1 controlled by distant raw inputs
        return tuple(y & (3 if x[(i+3) % len(x)] & 2 else 1)
                     for i, y in enumerate(x))
    if kind == 3:  # global positive threshold
        return x if sum(y.bit_count() for y in x) >= 8 else (0,) * len(x)
    return tuple(y & x[(i+1) % len(x)] for i, y in enumerate(x))


def checks():
    states = list(product((1, 2, 3), repeat=6))
    banks = {x: [] for x in states}
    transitions = losses = visits = 0
    for kind in range(5):
        for block, h in [((0, 1, 2, 3), 1), ((0, 1, 2, 3), 2), ((0, 0, 1, 1), 2)]:
            tabs = {x: analyze(k4, block, controls(x, kind), h) for x in states}
            for x in states:
                t = tabs[x]
                for s in (0, 3, 6, 9, 12):
                    veto = t is not None and len(t) > s
                    acc = t is not None and len(t) >= s and (s > 0 or bool(x[0] & 1))
                    banks[x].append((acc or veto, veto))
            for x in states:
                t = tabs[x]
                if t is None:
                    continue
                y = controls(x, kind)
                bad = {(i, b) for i, (u, v) in enumerate(k4)
                       if x[i] == 3 and block[u] != block[v] for b in (1, 2)
                       if not (y[i] & b) or any(e == i for e, _ in t)}
                for i, v in enumerate(x):
                    if v != 3:
                        continue
                    for b in (1, 2):
                        z = x[:i] + (b,) + x[i+1:]
                        o = tabs[z]
                        transitions += 1
                        assert o is None or o <= t
                        if (i, b) in bad:
                            assert o is None or o < t
                            losses += 1
    for x in states:
        for z in product(*[(1, 2, 3) if a == 3 else (a,) for a in x]):
            upper, lower = banks[x], banks[z]
            assert all(a >= c and b >= d for (a, b), (c, d) in zip(upper, lower))
            if sum(b for _, b in upper) == sum(b for _, b in lower):
                assert all(not (c and not d) or (a and not b)
                           for (a, b), (c, d) in zip(upper, lower))
                visits += 1
    return transitions, losses, visits


def cut_tests():
    n = 12
    # Prism, with adjacent contractions and both missing and forced edges.
    edges = tuple((a+i, a+(i+1) % 6) for a in (0, 6) for i in range(6))
    edges += tuple((i, i+6) for i in range(6))
    cuts = 0
    for _ in range(250):
        block = list(range(n))
        h = rng.choice((1, 2, 3))
        for u, v in rng.sample(edges, len(edges)):
            if block.count(block[u]) + block.count(block[v]) <= h:
                block = [block[u] if a == block[v] else a for a in block]
        y = [rng.choice((1, 3, 3, 3, 3)) for _ in edges]
        t = analyze(edges, block, y, h)
        possible = []
        for take in product((0, 1), repeat=len(set(block))):
            d = dict(zip(sorted(set(block)), take))
            if 4 <= sum(d[a] for a in block) <= 8:
                possible.append(sum(p == 3 and d[block[u]] != d[block[v]]
                                    for p, (u, v) in zip(y, edges)))
        assert min(possible) <= len(t) + 4*h + 1
        cuts += 1
    return cuts


if __name__ == "__main__":
    print("transitions, forbidden, tied levels", checks())
    print("prism cuts", cut_tests())
