"""Structural finite controls. Small widths deliberately need not be asymptotic."""
from itertools import combinations, combinations_with_replacement, product
from math import isqrt


def scans(banks, width):
    # Anchors on a single immutable sequence. No full bank cache.
    for e in range(width):
        prev = None
        for b in range(banks):
            cur = None
            for j in range(width):
                val = b * width + j
                if j == e:
                    cur = val
                if prev is not None:
                    yield prev, val
                if j > e:
                    yield cur, val
            prev = cur


def edge_check():
    count = 0
    for n in range(1, 10):
        for w in range(1, 10):
            got = list(scans(n, w))
            want = [(i, j) for i, j in combinations(range(n*w), 2)
                    if j//w - i//w <= 1]
            assert sorted(got) == want
            count += len(want)
    return count


def tables():
    # Two rounds, two lanes, one key per bank. End labels are
    # singletons. Each lane's own middle label varies independently.
    xs = list(product(range(2), repeat=4))
    ys = list(product(range(2), repeat=2))
    gwords = [sum(1 << (4*j + 2*x[j] + x[j+1]) for j in range(3)) for x in xs]
    rwords = [[sum(1 << (4*j + 2*x[j] + y[j % 2]) for j in range(4))
               for y in ys] for x in xs]
    for edges in range(1 << 12):
        for x, need in zip(xs, gwords):
            seen = all(edges >> (4*j + x[j]*2 + x[k]) & 1 for j,k in scans(4, 1))
            assert seen == (edges & need == need)
    for triples in range(1 << 16):
        # Directly compute the two lane projections, then compare x by x.
        supported = [{(bit, e) for bit, e in product(range(2), repeat=2)
                      if triples >> (4*j + 2*bit + e) & 1} for j in range(4)]
        for x, options in zip(xs, rwords):
            possible = [{e for bit, e in avail if bit == key}
                        for key, avail in zip(x, supported)]
            over_lanes = bool(possible[0] & possible[2] and possible[1] & possible[3])
            assert over_lanes == any(triples & need == need for need in options)
    # Both predicates were checked for each x. Their conjunction
    # therefore agrees for all pairs of tables, safe or planted.
    return len(xs) * ((1 << 12) + (1 << 16))


def cuts():
    total = forced = 0
    for t, g, w in [(2, 2, 2), (3, 2, 2), (4, 2, 1), (5, 3, 1)]:
        weights = [1, 3, 7][:g]
        edges = list(scans(t*g, w))
        if w == 1:
            for m in combinations(range(t*g), t*g//2):
                _, crossed = one_cut(t, g, w, set(m), weights, edges)
                total += 1
                forced += int(crossed >= sum(weights))
        else:
            for side in product(range(2), repeat=t*g*w):
                early = {i for i, b in enumerate(side) if b}
                if len({i // w for i in early}) != t*g//2:
                    continue  # w=2, lower median is the earlier key
                _, crossed = one_cut(t, g, w, early, weights, edges)
                total += 1
                forced += int(crossed >= sum(weights))
    return total, forced


def one_cut(t, g, w, early, weights, edges):
    median = [sum(i in early for i in range(b*w, (b+1)*w))*2 >= w
              for b in range(t*g)]
    changes = sum(p != q for p, q in zip(median, median[1:]))
    # An edge split by the marks forces at least one endpoint.
    split = [(i,j) for i,j in edges if (i in early) != (j in early)]
    if w == 1:
        # Any subset of a path's edges has degree at most two.
        assert len(split) == changes
    else:
        # Exhaust every potential cheaper set of fixed labels.
        for k in range((w*changes + 3)//4):
            for choice in combinations(range(t*g*w), k):
                assert any(i not in choice and j not in choice for i,j in split)
    rows = [median[i:i+g] for i in range(0, t*g, g)]
    assert sum(any(row) and not all(row) for row in rows) <= changes
    if sum(median) > changes*g:
        assert any(all(row) for row in rows)
    if len(median)-sum(median) > changes*g:
        assert any(not any(row) for row in rows)
    crossed = 0
    for l, weight in enumerate(weights):
        path = [((r*g+l)*w+i) in early for r in range(t) for i in range(w)]
        amount = sum(x != y for x,y in zip(path, path[1:]))
        crossed += weight * amount
    if any(all(row) for row in rows) and any(not any(row) for row in rows):
        assert crossed >= sum(weights)
    return changes, crossed


def field_bits():
    intervals = [(l,r) for l in range(4) for r in range(l,4)]
    count = 0
    for spans in combinations_with_replacement(intervals, 5):
        meet = sum(max(l,a) <= min(r,b) for (l,r),(a,b) in combinations(spans,2))
        depth = max(sum(l <= i <= r for l,r in spans) for i in range(4))
        assert meet <= len(spans) * (depth-1)
        count += 1
    # The middle triple's sign is not determined by support and timestamps.
    # Path keys 0,1,2 have endpoints (0,1), (1,2), (2,3) respectively.
    def story(bit):
        raw = [(0,1), (2,1), (1,bit), (1,bit), (0,1), (2,1)]
        when = [[i for i,(k,b) in enumerate(raw) if b and v in (k,k+1)]
                for v in range(4)]
        return raw, [(min(pos),max(pos)) for pos in when]
    left, f = story(1)
    right, h = story(0)
    assert f == h
    def compatible(transcript):
        return all(len({b for j,b in transcript if k == j}) <= 1 for k in range(3))
    assert compatible(left) and compatible(right)
    assert not compatible(left[:3] + right[3:])
    assert max(f[1][0],f[2][0]) <= min(f[1][1],f[2][1])
    return count


def profiles():
    out = []
    for k in range(2, 11):
        a = 2**k
        h = [a*a//j for j in range(1, a+1)]  # harmonic, unequal
        b = isqrt(sum(h))
        heavy = [x//32 for x in h if x >= b]
        assert sum(x for x in h if x < b) <= a*b
        assert all(32*y <= x for x,y in zip(h,heavy))
        out.append((a, sum(h)//a**2, len(heavy)))
    return out


if __name__ == "__main__":
    print("edges", edge_check(), "table-vector tests", tables())
    print("median cuts, at least total lane weight", cuts())
    print("interval families", field_bits(), "opposite-answer control passed")
    print("length bits, floor of relative sum, heavy lanes", profiles())
