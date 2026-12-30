"""Small checks for the block face and the weighted rectangle argument."""
from itertools import product
from collections import defaultdict
from cells import closed_rectangles


def sets(n):
    return range(1 << n)


def bit(mask, i):
    return (mask >> i) & 1


def local(h):
    # A matched pair has copy bits on opposite banks.
    count = 0
    for a, b, copy_a, copy_b in product(range(2), repeat=4):
        if a+copy_a != 2*a*copy_a or b+copy_b != 2*b*copy_b:
            continue
        for u, v in product(sets(h), repeat=2):
            if u*(1-copy_a) == v*(1-copy_b) == 0:
                assert (a or not u) and (b or not v)
    # Full block marginals give these same implications on other pairs.
    for a, b, u, v in product(range(2), range(2), sets(h), sets(h)):
        if u*(1-a) or v*(1-b):
            continue
        conflict = sum(bit(u, i)*b + a*bit(v, i) - 2*bit(u, i)*bit(v, i)
                       for i in range(h))
        assert conflict >= 0
        if conflict:
            continue
        assert not a*b or u == v
        for s in sets(h):
            x, y = (u & s).bit_count(), (v & s).bit_count()
            raw = (a-x)*(b-y)
            other = raw + 1-a-b+x
            assert min(raw, other) >= 0
            if a*b:
                assert raw == (1-x)**2 and other == x*(x-1)
            else:
                assert raw == 0
            count += 1
    return count


def check(p, r, h):
    W, Z = 2**p, 4**r
    edges = list(product(range(r), repeat=2))
    keys = list(product(edges, sets(h), sets(p)))
    cols = list(product(range(p), sets(r), sets(r), sets(h)))
    labels = [0]*p
    forced = {e: 0 for e in edges}
    payload = [[0]*(1 << h) for j in range(p)]
    for i, (j, a, b, t) in enumerate(cols):
        labels[j] |= 1 << i
        payload[j][t] |= 1 << i
        for e in edges:
            if bit(a, e[0]) * bit(b, e[1]):
                forced[e] |= 1 << i
    supports, marks = [], []
    for (l, d), s, q in keys:
        support = marked = 0
        for i, (j, a, b, t) in enumerate(cols):
            left, right = bit(a, l), bit(b, d)
            z = (s & t).bit_count()
            x, y = left*z, right*z
            val = (left-x)*(right-y)+(1-bit(q, j))*(1-left-right+x)
            assert val >= 0
            if val:
                support |= 1 << i
            if z == 0 and bit(q, j)*left*right:
                assert val == 1
                marked |= 1 << i
        assert support.bit_count() < len(cols)
        supports.append(support)
        marks.append(marked)
    total = sum(x.bit_count() for x in marks)
    assert 8*total == p*r*r*3**h*W*Z
    count = largest = 0
    for selected, mask in closed_rectangles(supports, len(cols)):
        count += 1
        mass = sum((mask & marks[i]).bit_count() for i in selected)
        largest = max(largest, mass)
        if not mass:
            continue
        pieces = {j: mask & labels[j] for j in range(p) if mask & labels[j]}
        pairs = {j: {e for e in edges if not (pieces[j] & ~forced[e])}
                 for j in pieces}
        # If either side has no forced one, no pair uses this label.
        # Treat both counts as zero in this finite upper estimate.
        sizes = {j: sum(len({e[d] for e in pairs[j]}) for d in (0, 1)) for j in pieces}
        order = sorted(pieces, key=sizes.get)
        rowsets = defaultdict(list)
        for i in selected:
            e, s, q = keys[i]
            rowsets[e, s].append(q)
        charge = [0]*p
        valid = defaultdict(set)
        for (e, s), masks in rowsets.items():
            active = [j for j in order if e in pairs[j]]
            if not active:
                continue
            rank = order.index(active[0])
            n = sizes[active[0]]
            assert all(not bit(q, j) for q in masks for j in order if j not in active)
            for t in sets(h):
                seen = [j for j in active if pieces[j] & payload[j][t]]
                if not seen:
                    continue
                assert (s & t).bit_count() != 1
                if s & t:
                    continue
                valid[e].add((s, t))
                assert all(bit(q, j) for q in masks for j in seen)
                c = sum((pieces[j] & payload[j][t]).bit_count() for j in seen)
                assert c*2**n <= len(seen)*Z
                assert len(masks)*2**(rank+len(seen)) <= W
                charge[rank] += len(masks)*c
        assert all(len(hits) <= 2**h for hits in valid.values())
        assert sum(charge) == mass
        assert all(8*value*2**i <= W*Z*2**h for i, value in enumerate(charge))
        assert 4*mass <= W*Z*2**h
    return count, largest, total


if __name__ == "__main__":
    print("local assignments and subsets", sum(local(h) for h in range(1, 8)))
    for size in [(2, 2, 1), (2, 2, 2), (3, 2, 2), (2, 3, 1)]:
        print("p, r, h, rectangles, max marks, total marks", *size, *check(*size))
