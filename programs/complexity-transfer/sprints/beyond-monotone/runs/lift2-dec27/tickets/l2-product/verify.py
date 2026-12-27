"""Exact finite tests for partial AND, ternary ports and external masks."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import runpy
import subprocess


def boundary(n, edges, mask):
    z = 0
    for i, (a, b) in enumerate(edges):
        if mask >> i & 1:
            z ^= (1 << a) ^ (1 << b)
    return z & ((1 << n) - 1)


def star(edges, v):
    return sum(1 << i for i, edge in enumerate(edges) if v in edge)


def raw_row(n, edges, x):
    return frozenset((i, x & star(edges, i)) for i in range(n))


def raw_column(n, edges, b, charge):
    # Only enumerate actual star tuples using a sparse bit mask.
    ports = set()
    for i in range(n):
        mask = star(edges, i)
        a = mask
        while True:
            if (a & b).bit_count() % 2 == (charge >> i & 1):
                ports.add((i, a))
            if a == 0:
                break
            a = (a - 1) & mask
    return frozenset(ports)


def partial(n, edges):
    # First two edges are variable. First endpoint of each is its anchor.
    var = edges[:2]
    ext = ((1 << len(edges)) - 1) ^ 3
    assert len({i for p in var for i in p}) == 4
    binary = [(0, 1)]
    alphabet = sorted(raw_row(2, binary, 0) | raw_row(2, binary, 1))
    words = [frozenset(t for i, t in enumerate(alphabet) if j >> i & 1)
             for j in range(16)]
    pos = [any(raw_row(2, binary, x) <= w for x in (0, 1)) for w in words]
    neg = [any(w <= raw_column(2, binary, b, 1) for b in (0, 1)) for w in words]
    assert not any(a and b for a, b in zip(pos, neg))

    def lift(i, j, fixed):
        p = {(v, fixed & star(edges, v)) for v in range(n) if not star(var, v)}
        for k, idx in enumerate((i, j)):
            for side, addr in words[idx]:
                v = var[k][side]
                p.add((v, (fixed & star(edges, v)) | (addr << k)))
        return frozenset(p)

    images = {(i, j): lift(i, j, ext) for i in range(16) for j in range(16)}
    rows = [raw_row(n, edges, x | ext) for x in range(4)]
    for (i, j), w in images.items():
        assert any(x <= w for x in rows) == (pos[i] and pos[j])
    available = {boundary(n, edges, b) for b in range(0, 1 << len(edges), 4)}
    tally = Counter()
    for charge in range(1 << n):
        if charge.bit_count() % 2 == 0:
            continue
        columns = [raw_column(n, edges, b, charge) for b in range(1 << len(edges))]
        admissible = [charge ^ (1 << v) in available for v, _ in var]
        active = [True, True]
        for (i, j), w in images.items():
            hit = any(w <= y for y in columns)
            for k, z in enumerate((i, j)):
                if neg[z]:
                    active[k] &= hit
            if all(admissible) and (neg[i] or neg[j]):
                assert hit
                if pos[i] or pos[j]:
                    tally["OR conflicts"] += 1
            if all(admissible) and pos[i] and pos[j]:
                assert not hit
            tally["word pairs"] += 1
        assert active == admissible
        for k in (0, 1):
            # Active raw zero column, inactive top. This single test is exact.
            zero = words.index(raw_column(2, binary, 0, 1))
            i, j = ((zero, 15) if not k else (15, zero))
            assert any(images[i, j] <= y for y in columns) == admissible[k]
            if admissible[k] and not any(lift(i, j, 0) <= y for y in columns):
                tally["zero address failures"] += 1
        tally["valid charges" if all(admissible) else "invalid charges"] += 1
    assert tally["zero address failures"] and tally["OR conflicts"]
    print(f"partial AND, n={n}", dict(tally))


# Use bit 0 for membership of one, bit 1 for membership of zero.
LETTERS = (1, 2, 3)
PASS = [(x, y) for x in LETTERS for y in LETTERS if (x & y) in (1, 2)]
EDGE = [(0, 5), (1, 6)] + [p for p in combinations(range(5), 2) if p != (0, 1)]
CLIQUE = [(i, i+4) for i in range(4)] + list(combinations(range(4), 2))
SINGLE = [(0, i) for i in range(1, 5)]


def possibilities(edges, n, links):
    # For each raw Bob column, the OR of all coherent local AND witnesses.
    # External stubs start at index n and carry no local check.
    all_good = (1 << n) - 1
    limit = 1 << len(edges)
    sums = [boundary(n, edges, z) for z in range(limit)]
    enabled = []
    count = 0
    for y in range(limit):
        seen = set()
        for x in range(limit):
            if sums[x & y] != all_good:
                continue
            X, Y = x % (1 << links), y % (1 << links)
            assert (X & Y).bit_count() % 2 == n % 2
            if links == 2:
                assert (X, Y) in PASS
            seen.add(X)
            count += 1
        if links == 2 and y % 4 == 0:
            assert not seen
        enabled.append(seen)
    print(f"local vertices={n} edges={len(edges)} satisfying={count}/{limit**2}")
    return enabled, sums


def prescribed_edge(x):
    # First and second link, then a two-edge path and the remaining matching.
    bits = x
    for e, value in [((0, 2), x >> 1), ((1, 2), x & 1), ((3, 4), 1)]:
        bits |= value << EDGE.index(e)
    return bits


def prescribed_core(xs, orient, split):
    sides = [(a >> d) & 1 for a, d in zip(xs, orient)]
    bits = sum(a << i for i, a in enumerate(sides))
    if split:
        for i in range(1, 4):
            other = xs[i] >> (1-orient[i]) & 1
            bits |= other << CLIQUE.index((0, i))
    return bits


def comparisons():
    masks, edge_sums = possibilities(EDGE, 5, 2)
    for x, y in product(LETTERS, repeat=2):
        a, b = prescribed_edge(x), prescribed_edge(y)
        assert (edge_sums[a & b] == 31) == ((x, y) in PASS)
        if (x, y) in PASS:
            assert x in masks[b]
    assert len(PASS) == 6
    for v in (0, 1, 2):
        assert len({prescribed_edge(x) & star(EDGE, v) for x in LETTERS}) == 3
    seen = {(x, y % 4) for y, xs in enumerate(masks) for x in xs}
    assert seen == set(PASS)
    # Check every compatible star, including all possible head offsets.
    # The product-column-to-ternary direction uses only the two local facts
    # above and the single parity of each successful core.
    for split in (False, True):
        edges, order = (CLIQUE, 4) if split else (SINGLE, 1)
        allowed, sums = possibilities(edges, order, 4)
        valid = 0
        for orient in product((0, 1), repeat=4):
            col = {x: prescribed_core(x, orient, split)
                   for x in product(LETTERS, repeat=4)}
            for star_pairs in product(PASS, repeat=4):
                xs, ys = zip(*star_pairs)
                target = ((sum(orient)+order) % 2)
                value = sum((x & y) == 1 for x, y in star_pairs) % 2
                a, b = col[xs], col[ys]
                assert (sums[a & b] == (1 << order)-1) == (target == value)
                if value == target:
                    assert (a & 15) in allowed[b]
                    valid += 1
            assert len({a & 15 for a in col.values()}) == 16
        print(f"clique={split} passing core stars={valid}/{16*6**4}")
    assert 8*(4*512+511) + 4*256 + 256-81 == 21671
    assert (3*64+63)*16 == 4080
    assert 65 + 2*3*26 == 221 and 4*80 - 65 == 255


def replacements(n, edges):
    # Odd K5 base and even octahedron. Try every singleton target.
    sizes = [4 if i == 0 and n % 2 == 0 else 1 for i in range(n)]
    c = sum((size & 1) << i for i, size in enumerate(sizes))
    base = 0  # parity of the initial indegree vector
    for _, w in edges:
        base ^= 1 << w
    reversals = {boundary(n, edges, i): i for i in range(1 << len(edges))}
    for r in range(n):
        flip = reversals[c ^ (1 << r) ^ base]
        cores = [[sum(sizes[:i])+j for j in range(m)] for i, m in enumerate(sizes)]
        out = [e for k in cores for e in combinations(k, 2)]
        order = sum(sizes)
        taken = [0]*n
        actual = c
        for i, (u, v) in enumerate(edges):
            if flip >> i & 1:
                u, v = v, u
            actual ^= 1 << v
            nodes = list(range(order, order+5)) + [
                cores[t][taken[t] % sizes[t]] for t in (u, v)]
            out.extend((nodes[a], nodes[b]) for a, b in EDGE)
            taken[u] += 1
            taken[v] += 1
            order += 5
        assert actual == 1 << r and order == 11*n+3*(n % 2 == 0)
        assert len(set(tuple(sorted(p)) for p in out)) == len(out) == 2*order
        assert all(x != y for x, y in out) and order % 2
        assert all(star(out, i).bit_count() == 4 for i in range(order))
    print(f"replacements n={n} N={order} orientations={n}")


def simultaneous():
    # Reuse the committed finite host constructors only.
    path = Path(__file__).resolve().parents[1] / "l2-uniform-host" / "replay.py"
    blob = subprocess.check_output(["git", "hash-object", str(path)], text=True).strip()
    assert blob == "97a611d01737c988ce7a25cd880a8d5318be29d0"
    prev = runpy.run_path(str(path))
    for q, length in ((2, 4), (3, 4), (2, 5)):
        host = prev["Host"](q, length)
        core = host.charge
        n = len(host.adj)
        guest = set().union(*host.tree_edges.values())
        adj = [[(v, e) for v, e in row if e not in guest] for row in host.adj]
        # Linear forms over n-1 independent bits plus a constant in position core.
        sigma = [1 << i for i in range(n)]
        sigma[core] = (1 << n)-1
        for anchor in host.anchors:
            parents = prev["forest"](adj, {anchor}, host.vertices)
            defect = sigma.copy()
            defect[anchor] ^= 1 << core
            mask = [0]*len(host.edges)
            prev["solve"](parents, defect, mask)
            assert not any(defect) and not any(mask[f] for f in guest)
            resulting = sigma.copy()
            for f, (i, j) in enumerate(host.edges):
                resulting[i] ^= mask[f]
                resulting[j] ^= mask[f]
            assert resulting[anchor] == 1 << core
            assert all(a == 0 for i, a in enumerate(resulting) if i != anchor)
        print(f"all odd charges on {n} vertices, {len(host.anchors)} anchors, "
              f"{len(host.edges)-len(guest)} exterior edges")


if __name__ == "__main__":
    k5 = list(combinations(range(5), 2))
    partial(4, [(0, 1), (3, 2), (1, 2), (3, 0)])
    partial(5, [(0, 1), (2, 3)] + [p for p in k5 if p not in ((0, 1), (2, 3))])
    comparisons()
    replacements(5, k5)
    replacements(6, [(u, v) for u, v in combinations(range(6), 2) if u+v != 5])
    simultaneous()
