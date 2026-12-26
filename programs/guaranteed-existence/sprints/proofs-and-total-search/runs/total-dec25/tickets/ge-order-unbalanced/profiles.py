"""Exact tests of (1)-(8) and of the earlier deletion partition.

Standard library only. Run from this checkout with assertions enabled.
"""
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
import runpy

expand = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                            "ge-order-joint" / "joint.py"))["expand"]


def compositions(b, h):
    if b == 1:
        yield (h,)
        return
    for k in range(h+1):
        for tail in compositions(b-1, h-k):
            yield (k,) + tail


def columns(m, b):
    return [sum(1 << (i*b+j) for i in range(m)) for j in range(b)]


def hall_table(m, b, u):
    """Test all nonempty column sets directly, without using deletion terms."""
    row = (1 << b)-1
    required = [(mask, 1+sum(u[j] for j in range(b) if (mask >> j) & 1))
                for mask in range(1, 1 << b)]
    required.sort(key=lambda pair: (-pair[1], pair[0].bit_count()))
    values = []
    for graph in range(1 << (m*b)):
        rows = [(graph >> (i*b)) & row for i in range(m)]
        values.append(int(all(sum(bool(x & mask) for x in rows) >= need
                              for mask, need in required)))
    return values


def atom_checks(a, b):
    """Invert the positive monomial table, then glue all winner choices."""
    m = a-1
    full = (1 << b)-1
    tested = 0
    volume = Counter()
    for u in compositions(b, a-2):
        tested += 1
        atoms = hall_table(m, b, u)
        for j in range(m*b):
            bit = 1 << j
            for mask in range(len(atoms)):
                if not bit & mask:
                    atoms[mask] -= atoms[mask | bit]
        assert sum(atoms) == 0
        weight = {}
        total_copies = 0
        for mask, value in enumerate(atoms):
            y = tuple((mask >> (b*i)) & full for i in range(m))
            if any(r & ~s and s & ~r for r, s in combinations(y, 2)):
                assert value == 0
            for i in range(a):
                x = y[:i] + (full,) + y[i:]
                assert weight.setdefault(x, value) == value
                total_copies += 1
        assert total_copies == sum(x.count(full) for x in weight)
        assert sum(weight.values()) == (-1)**(a+1)
        volume[sum(abs(v) for v in weight.values())] += 1
    print(a, b, "compositions", tested, "residual atoms", tested * 2**(m*b),
          "glued absolute totals", dict(volume))


def all_cubes(a, b):
    """Evaluate every disjoint mixed pair by a recursion on negative cells."""
    m, h = a-1, a-2
    n = m*b
    cols = columns(m, b)
    events = Counter()
    touched = Counter()
    checks = 0
    for u in compositions(b, h):
        table = hall_table(m, b, u)

        def walk(pos, neg, bit, vals):
            # For the next cell pass it as absent, forced one, or forced zero.
            nonlocal checks
            if bit == (1 << n):
                value, = vals
                checks += 1
                if value:
                    edges = pos | neg
                    sizes = tuple((c & edges).bit_count() for c in cols)
                    assert all(k >= 1+t for k, t in zip(sizes, u))
                    if edges.bit_count() <= b+h:
                        assert edges.bit_count() == b+h
                        assert value == (-1)**neg.bit_count()
                    touched[pos, neg] += 1
                    events[abs(value)] += 1
                return
            lo, hi = vals[::2], vals[1::2]
            walk(pos, neg, bit*2, lo)
            walk(pos | bit, neg, bit*2, hi)
            walk(pos, neg | bit, bit*2, [x-y for x, y in zip(lo, hi)])

        walk(0, 0, 1, table)
    assert checks == 3**n * comb(b+h-1, h)
    for (p, q), count in touched.items():
        assert count <= comb((p | q).bit_count()-b, h)
    print(a, b, "mixed tests", checks, "nonzero by magnitude", dict(events))


def tree(edges, m, b):
    """For the exact budget test connectivity instead of evaluating (3)."""
    assert edges.bit_count() == m+b-1
    seen = {0}
    pairs = []
    while edges:
        cell = edges & -edges
        edges ^= cell
        i, j = divmod(cell.bit_length()-1, b)
        pairs.append((i, m+j))
    old = 0
    while len(seen) > old:
        old = len(seen)
        for i, j in pairs:
            if i in seen or j in seen:
                seen.update([i, j])
    return len(seen) == m+b


def partition(a, b):
    issued = expand(a, b)
    cap, h = 2*b+a-2, a-2
    count = comb(a+b-3, h)
    assert len({(p, q) for p, q, _ in issued}) == len(issued)
    assert (a-1)*len(issued) <= 16*b*b*count
    rows = [((1 << b)-1) << (i*b) for i in range(a)]
    cols = columns(a, b)
    hits, signed, top = Counter(), Counter(), Counter()
    top_masks = Counter()
    for p, q, _ in issued:
        edges = p | q
        assert edges.bit_count() <= cap
        if edges.bit_count() < cap:
            continue
        u = tuple((c & edges).bit_count()-2 for c in cols)
        top[u] += 1
        top_masks[edges] += (-1)**q.bit_count()
        wins = [i for i, r in enumerate(rows) if p & r == r]
        if not wins:
            continue
        if min(u) < 0:
            continue
        responses = set()
        for i in wins:
            cut = (1 << (b*i))-1
            residual = (edges & cut) | ((edges >> b) & ~cut)
            responses.add(tree(residual, a-1, b))
        assert len(responses) == 1
        if True in responses:
            hits[u] += 1
            signed[u] += (-1)**q.bit_count()
    assert len(hits) == count and all(v == (-1)**(a+1) for v in signed.values())
    assert all(v == 1 for v in hits.values())
    assert not any(top_masks.values())
    if a < b:
        assert top == Counter({u: 2 for u in hits})
    else:
        assert sum(top.values()) == 4*count
    print(a, b, "terms", len(issued), "top", sum(top.values()), "classes", count, "row hits",
          dict(Counter(hits.values())))


def priority_failure(a, b):
    masks = expand(a, b)
    # Row one loses at column two, row two at column one, row three wins.
    full = (1 << b)-1
    x = (full-2) | ((full-1) << b) | (full << (2*b))
    outputs = [label for p, q, label in masks if p & x == p and not q & x]
    assert outputs == ["rectangle"]
    assert [i for i in range(a) if ((x >> (i*b)) & full) == full] == [2]
    # The first-zero source part (inclusion-exclusion) returns one.
    source = sum((-1)**(subset.bit_count()+1)
                 for subset in range(1, 1 << a)
                 if all(((x >> (i*b)) & full) == full
                        for i in range(a) if (subset >> i) & 1))
    assert source + len(outputs) == 2
    print(a, b, "hybrid output", source + len(outputs))


if __name__ == "__main__":
    for dims in [(3, 3), (3, 9), (4, 16)]:
        priority_failure(*dims)
    for dims in [(2, 4), (3, 5), (4, 4), (4, 5)]:
        atom_checks(*dims)
    for dims in [(2, 5), (3, 4), (4, 4)]:
        all_cubes(*dims)
    for dims in [(2, 4), (3, 9), (4, 16), (5, 8), (6, 6), (7, 8)]:
        partition(*dims)
