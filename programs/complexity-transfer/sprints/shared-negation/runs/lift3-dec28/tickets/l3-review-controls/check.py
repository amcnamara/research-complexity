"""Finite adverse tests for the sparse placement. No asymptotic inference."""
from itertools import combinations_with_replacement, product
from math import prod


def replicas():
    m, d, threshold, base = 3, 3, 3, 4
    # A support might read every copy of a group or overlap another support.
    reps = [sum(1 << (i*d+j) for i, j in enumerate(xs))
            for xs in product(range(d), repeat=m)]
    sums, bad = [], []
    for support in range(1 << (m*d)):
        counts = [(support & rep).bit_count() for rep in reps]
        sizes = [((support >> (d*i)) & ((1 << d)-1)).bit_count() for i in range(m)]
        sums.append(sum(base**x for x in counts))
        assert sums[-1] == prod(d+(base-1)*s for s in sizes)
        bad.append(sum(1 << j for j, x in enumerate(counts) if x >= threshold))
    good = 0
    for u, v in combinations_with_replacement(range(len(sums)), 2):
        if sums[u] + sums[v] < len(reps)*base**threshold:
            assert (bad[u] | bad[v]).bit_count() < len(reps)
            good += 1
    # Outside the hypothesis, individually avoidable supports can cover everything.
    full = (1 << (m*d))-1
    assert 0 < bad[full-1] < (1 << len(reps))-1
    assert 0 < bad[full-6] < (1 << len(reps))-1
    assert (bad[full-1] | bad[full-6]).bit_count() == len(reps)
    return len(sums), good


def corners():
    # L = OR on two bits and R = AND on two bits.
    # An endpoint pair h <= L or R, j >= R extends via H = h and X,
    # J = j or (L and X), with a single data bit X.
    grid = range(4)
    pairs = list(product(grid, repeat=2))
    def up(mask, l, r):
        return bool(mask & (1 << (4*l+r)))

    covers = [(1 << i, 1 << (i | b)) for i in range(16)
              for b in (1, 2, 4, 8) if not i & b]
    maps = [u for u in range(1 << 16)
            if all(not u & p or u & q for p, q in covers)]
    assert len(maps) == 168
    hs = [h for h in maps if all(not up(h, 0, r) for r in range(3))]
    js = [j for j in maps if all(up(j, l, 3) for l in grid)]
    fail = conflict = 0
    for h, j in product(hs, js):
        top = {(l, r) for l, r in pairs if l and r < 3 and not up(h, l, r)}
        bottom = {(l, r) for l, r in pairs if l and r < 3 and up(j, l, r)}
        if top & bottom:
            continue
        fail += 1
        conflict += bool(top and bottom)
        # With no common pair each order gives an exact interpolant.
        excluded = [l for l in range(1, 4) if all((l, r) in top for r in range(3))]
        if excluded:
            assert all(up(j, excluded[0], r) == (r == 3) for r in grid)
        else:
            assert all(any(up(h, l, r) for r in range(3)) == bool(l) for l in grid)
        accepted = [r for r in range(3) if all((l, r) in bottom for l in range(1, 4))]
        if accepted:
            assert all(up(h, l, accepted[0]) == bool(l) for l in grid)
        else:
            assert all(all(up(j, l, r) for l in range(1, 4)) == (r == 3) for r in grid)
    assert 0 < conflict < fail < len(hs)*len(js)
    return len(hs)*len(js), fail, conflict


def transfers():
    # Columns in two data rows. A third, always empty row can have target one.
    # Enumerate all subsets of enabled columns for each of these tiny examples.
    z, left, right = 8, 16, 32
    count = 0
    for n in range(4):
        for cols in product(range(4), repeat=n):
            for x in range(1 << n):
                data = {0}
                for i, col in enumerate(cols):
                    if x >> i & 1:
                        data |= {v ^ col for v in data}
                for t, l, r in product(range(8), range(4), range(4)):
                    # Each control has two separately enabled copies.
                    effects = data.copy()
                    for col in [z ^ right, z ^ left ^ t] + [left]*l.bit_count() + [right]*r.bit_count():
                        effects |= {v ^ col for v in effects}
                    assert (z in effects) == bool(r or (l and t in data))
                    count += 1
    return count


def physical():
    # Four binary sockets around a cycle. Socket 0 demands outgoing label one,
    # socket 1 needs the matching permission. Sockets 2 and 3 are unrestricted.
    # This small four-regular completion tests the wiring, not expansion.
    inc, edges, parity = [], [], set()

    def vertex():
        inc.append(0)
        return len(inc)-1

    def link(i, j):
        assert i != j and not (inc[i] & inc[j])
        e = 1 << len(edges)
        edges.append(e)
        inc[i] |= e
        inc[j] |= e
        return e

    leaf = {key: vertex() for key in product(range(4), range(2), range(2))}
    cell = {}
    slope = 0
    for i, bit in product(range(4), range(2)):
        a, b = vertex(), vertex()
        parity.update([a, b])
        mid = link(a, b)
        first = [link(a, leaf[i, j, bit]) for j in range(2)]
        last = [link(b, leaf[(i+1) % 4, bit, j]) for j in range(2)]
        for p, q in product(range(2), repeat=2):
            cell[i, bit, p, q] = first[p] | mid | last[q]
        if i == 0:
            slope |= inc[a] | inc[b]

    # Unit tree with the anchor and four tuple leaves.
    anchor, root, a, b = (vertex() for _ in range(4))
    parity.update([root, a, b])
    unit = link(root, anchor) | link(root, a) | link(a, leaf[0, 0, 1])
    link(a, leaf[0, 0, 0])
    link(root, b)
    for j in range(2):
        link(b, leaf[0, 1, j])
    slope |= inc[root] | inc[a] | inc[b]
    path = [vertex() for _ in range(6)] + [anchor]
    stem = [link(i, j) for i, j in zip(path, path[1:])]
    slope |= sum(stem)
    used = len(inc)
    active = inc.copy()
    # Exterior requests, a cycle and a matching complete degree four.
    for _ in range(160):
        vertex()
    requests = [i for i, m in enumerate(inc) for _ in range(4-m.bit_count())]
    ext = [vertex() for _ in requests]
    assert len(ext) % 2 == 0
    for i, j in zip(requests, ext):
        link(i, j)
    for i, j in enumerate(ext):
        link(j, ext[i-1])
    for i in range(len(ext)//2):
        link(ext[i], ext[i+len(ext)//2])
    assert all(m.bit_count() == 4 for m in inc)

    def subsets(mask):
        out = {0}
        while mask:
            bit = mask & -mask
            out |= {x | bit for x in out}
            mask ^= bit
        return out

    lists = [{0, star} for star in active]
    for i in parity:
        lists[i] = {m for m in subsets(active[i]) if not m.bit_count() % 2}
    lists[path[0]] = {stem[0]}
    for (i, p, q), j in leaf.items():
        if i == 1 or (i == 0 and (p, q) != (0, 1)):
            lists[j] = {0}
    data = leaf[1, 1, 0]
    decoy = leaf[1, 1, 1]
    v = len(inc)
    lists.extend({0} for _ in range(v-used))
    base = sum(map(len, lists))
    padding = 15*(v-used)
    assert 16*used < v and base < v+v and base+padding > 15*v

    def row(bits):
        return unit | sum(stem) | sum(cell[i, bits[i], bits[i-1], bits[(i+1) % 4]]
                                      for i in range(4))

    def violates(word):
        return {i for i, m in enumerate(inc) if word & m not in lists[i]}

    good, alternate = row([1, 0, 0, 0]), row([1, 1, 0, 0])
    assert violates(good) == {data}
    # Negative control. Releasing a second pinned leaf would defeat rejection.
    assert violates(alternate) == {decoy}
    lists[data].add(active[data])
    assert not violates(good) and sum(map(len, lists)) == base+1
    lists[data].remove(active[data])
    # Omit any single interior equality at the bottom. Every smaller region
    # misses one such vertex and uses the corresponding global edge vector.
    for i in range(1, len(stem)):
        assert violates(sum(stem[:i])) == {path[i]}

    for i in range(used, v):
        lists[i] = subsets(inc[i])
    assert sum(map(len, lists)) == base + padding
    # At the top of the failing face, check BOTH table entries via the affine
    # slope formula. Offset the demand from the source to a different vertex.
    offset = stem[0]
    for i, allowed in enumerate(lists):
        for m in allowed:
            value = ((slope & m) ^ (offset & inc[i])).bit_count() % 2
            assert value == (i == path[1])
    lists[data].add(active[data])
    assert sum(map(len, lists)) == base+padding+1
    # At maximum padding the source and all path interiors are still fixed.
    # No response confined to the region can traverse its first missing edge.
    tested = 0
    for mask in range(1, 1 << len(path), 2):
        if mask.bit_count() >= len(stem)-1:
            continue
        gap = next(i for i in range(1, len(path)) if not mask >> i & 1)
        assert lists[path[0]] == {stem[0]}
        for i in range(1, gap):
            assert lists[path[i]] == {0, stem[i-1] | stem[i]}
        assert inc[path[gap]] & stem[gap-1]
        tested += 1
    return v, used, base, padding, tested


if __name__ == '__main__':
    for test in (replicas, corners, transfers, physical):
        print(test.__name__, test())
