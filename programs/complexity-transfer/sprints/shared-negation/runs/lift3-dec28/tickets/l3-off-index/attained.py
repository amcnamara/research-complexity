"""Additional controls for masks, unit extension and the shifted readout."""
from collections import Counter, deque
from itertools import combinations, product
from random import Random
from controls import pair, parity, support, dirs, rank, le

counts = Counter()


def edge_orientation(p, e, n):
    j = e if p != e else (e+1) % n
    c = (e+1) % n if j == e else e
    return c, j


def isolate(p, c, n):
    src = {p, c}
    active = {(v+i) % n for v in src for i in (-1, 1)} - src
    return src, active


def isolated_unit(direction, src, e, n):
    """Enumerate local directions with the selected boundary vector."""
    for values in product(*(direction[v] for v in sorted(src))):
        choice = dict(zip(sorted(src), values))
        if all(((choice[i] >> 1 if i in src else int(k == e)) ==
                (choice[j] & 1 if j in src else int(k == e)))
               for k in range(n) for i, j in [(k, (k+1) % n)]
               if i in src or j in src):
            return True
    return False


def direct_unit(direction, active, e, n):
    """Compare against the homogeneous system on the entire cycle."""
    for z in range(1 << n):
        if all(pair(z, v, n) == pair(1 << e, v, n) for v in active) and all(
                pair(z, v, n) in direction[v] for v in range(n) if v not in active):
            return True
    return False


def unit_comparison():
    n = 5
    options = [dirs(r) for r in (1, 3, 5, 9, 15)]
    assert len({frozenset(v) for v in options}) == 5
    for vals in product(options, repeat=2):
        for p, e in product(range(n), repeat=2):
            c, j = edge_orientation(p, e, n)
            src, active = isolate(p, c, n)
            assert j in active and p not in active and c not in active
            direction = [options[v % 2] for v in range(n)]
            for u, row in zip(sorted(src), vals):
                direction[u] = row
            expected = direct_unit(direction, active, e, n)
            assert expected == isolated_unit(direction, src, e, n)
            counts["unit_yes" if expected else "unit_no"] += 1


def cycle():
    """Exhaust nonempty slope sets, varying pins and ranks, on eight vertices."""
    n = 8
    rng = Random(8263)
    cases = [(p, e, *isolate(p, edge_orientation(p, e, n)[0], n))
             for p, e in product(range(n), repeat=2)]
    for beta in range(1, 1 << n):
        # Move the odd right side to the first end of a used edge by offsets.
        charged = support(beta)[0]
        for trial in range(3):
            rows = []
            for v in range(n):
                row = sum(1 << t for t in range(4) if
                          parity(pair(beta, v, n) & t) == (v == charged))
                if trial:
                    row = rng.choice([w for w in range(1, 16) if w | row == row])
                rows.append(row)
            direction = [dirs(x) for x in rows]
            r = list(map(rank, rows))
            total = sum(r)
            setup = []
            for p, e, src, active in cases:
                unit = isolated_unit(direction, src, e, n)
                t = 2*len(active)
                w = sum(r[v] for v in active)
                if beta >> e & 1:
                    assert w < t and not unit
                    counts["slope_blocks"] += 1
                setup.append((p, unit, w, t))
            for a in range(9, total+1):
                data = [15] * n
                for p, unit, w, t in setup:
                    h, exterior = a-t, total-w
                    assert 1 <= h <= exterior
                    if w < t:
                        assert h < exterior
                        data[p] &= 15 if unit else rows[p]
                assert le(data, rows) and le(rows, data)
                counts["high_negatives"] += 1


def distinct_masks():
    n = 768
    sets = set()
    # For each oriented edge, assign distinct port-labelled active triples.
    # One port on this control is a local permission for a two-bit tuple.
    for j in range(n):
        candidates = deque(combinations((v for v in range(n) if v % 2 != j % 2), 2))
        for c in ((j-1) % n, (j+1) % n):
            for p in range(n):
                if p == j:
                    continue
                for _ in range(4):
                    # A skipped pair can be used later for a different port.
                    for _trial in range(len(candidates)):
                        u, v = candidates.popleft()
                        if not {u, v} & {c, p}:
                            break
                        candidates.append((u, v))
                    else:
                        raise AssertionError("out of candidate pairs")
                    triple = tuple(sorted((j, u, v)))
                    assert triple not in sets
                    sets.add(triple)
        if j == 7:
            break
    counts["triples_eight_anchors"] = len(sets)


def attainability():
    """At each live index, both pivot statuses on coherent subcube lists."""
    n = 8
    for active in ({0}, {0, 2, 4}, {0, 1, 3}):
        e = n-1  # from the exterior vertex n-1 to 0
        cut_end = (e, 1)
        inside = [(i, k) for i in active for k in range(2)]
        outside = [(i, k) for i in range(n) if i not in active for k in range(2)
                   if (i, k) != cut_end]
        for t in range(1, len(inside)+1):
            for h in range(1, len(outside)+1):
                for flag in (0, 1):
                    choices = set(inside[:t] + outside[:h-flag])
                    if flag:
                        choices.add(cut_end)
                    rows = [sum(1 << a for a in range(4)
                                if all((i, k) in choices for k in support(a)))
                            for i in range(n)]
                    assert all(r & 1 for r in rows)
                    assert sum(map(rank, rows)) == h+t
                    assert sum(rank(rows[i]) for i in active) == t
                    assert direct_unit(list(map(dirs, rows)), active, e, n) == bool(flag)
                    counts["matching_words"] += 1


if __name__ == "__main__":
    unit_comparison()
    cycle()
    distinct_masks()
    attainability()
    print(dict(counts))
