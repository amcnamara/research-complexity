"""Arithmetic and finite packet checks for carry-band.md. No compiled graphs."""
from collections import Counter
from itertools import combinations, product


def slopes(w, h, d, z):
    row = 3**d * z
    last = 2**(h-d) * z
    assert w <= row <= 6*w and w <= last <= 6*w
    rows = []
    used = 0
    for j in range(h):
        down = row > 3*w or (row == 3*w and j+1 == h and last == w)
        p, q = (1, 3) if down else (2, 1)
        used += down
        nxt, rem = divmod(p*row, q)
        assert rem == 0 and w <= nxt <= 6*w
        f = [(i*row)//w for i in range(w+1)]
        g = [(i*nxt)//w for i in range(w+1)]
        carry = [p*a-q*b for a, b in zip(f, g)]
        assert carry[0] == carry[-1] == 0
        assert all(-1 <= c <= 2 for c in carry)
        for i in range(w):
            u, v = f[i+1]-f[i], g[i+1]-g[i]
            assert 1 <= u <= 6 and 1 <= v <= 6
            assert p*u - q*v == carry[i+1]-carry[i]
        rows.append(carry)
        row = nxt
    assert used == d and row == last
    return rows


def sums():
    # Enumerate all integral trajectories without assuming the endpoint rule.
    tests = fixtures = ties = 0
    for w in range(1, 38):
        active = {(a, a, 0) for a in range(w, 6*w+1)}
        for h in range(1, 15):
            active = {(a, b*p//q, d+int(q == 3))
                      for a, b, d in active for p, q in ((2, 1), (1, 3))
                      if b*p % q == 0 and w <= b*p//q <= 6*w}
            predicted = set()
            for d in range(h+1):
                a, b = 3**d, 2**(h-d)
                for z in range(1, 6*w//max(a, b)+1):
                    if min(a, b)*z < w:
                        continue
                    predicted.add((a*z, b*z, d))
                    slopes(w, h, d, z)
                    fixtures += 1
                    ties += int(b*z in (w, 6*w))
            assert active == predicted
            tests += 1
    print("height/width pairs, floor arrays, terminal endpoint ties", tests, fixtures, ties)


def paths():
    # Reconstruct arbitrary uncut subintervals of a periodic floor array.
    # Include a free binary payload unrelated to the geometric fields.
    ok = wrapped = 0
    for h in range(4, 17):
        d = 0
        while 6**(d+1) <= 2**h:
            d += 1
        period = 3**d
        rows = slopes(period, h, d, 1)
        verts = list(zip(*rows))[:-1]
        assert len(set(verts)) == period
        modulus = max(2**(h-d), period)
        for offset in (0, 1, period//2, period-1):
            w = (modulus-1)//6
            assert 0 < w < period
            edges = [(verts[i % period], verts[(i+1) % period], (i*i+i//2) % 2)
                     for i in range(offset, offset+w)]
            labels = {u: (v, bit) for u, v, bit in reversed(edges)}
            src, = set(labels) - {v for _, v, _ in edges}
            recovered = []
            while src in labels:
                target, bit = labels.pop(src)
                recovered.append((src, target, bit))
                src = target
            assert recovered == edges
            ok += 1
            wrapped += int(offset+w > period)
    print("paths, including those crossing the period boundary", ok, wrapped)


def packets():
    # Three distinct queried rows, one named centre packet per row.
    # One-column windows of vertical radius one. Held packet names in all
    # three rows remain distinguished even after a query is dropped.
    a, b = "01101001", "10010110"
    h = 9
    coords = range(len(a))
    assert a[0] != b[0]
    assert all(Counter(combinations(a, k)) == Counter(combinations(b, k))
               for k in range(1, 4))

    def arrays(queries, prefer):
        touched = sorted({t for r in queries for t in range(r-1, r+2)})
        parts = []
        for t in touched:
            if not parts or parts[-1][-1]+1 != t:
                parts.append([])
            parts[-1].append(t)
        result = {}
        for part in parts:
            left, right = part[0] < 0, part[-1] >= h
            assert not (left and right)
            word = a if left else b if right else prefer
            result.update((t, word) for t in part)
        return result

    def hist(rows, queries, arr):
        touched = sorted({t for r in queries for t in range(r-1, r+2)})
        histogram = Counter()
        for where in product(coords, repeat=3):
            fixed = dict(zip(rows, where))
            obs = []
            for t in touched:
                xs = [fixed[r] for r in queries if abs(r-t) <= 1]
                # Outside the band packet positions are fixed. Inside, all
                # other names have a uniform injection given the tagged one.
                order = {x: j for j, x in enumerate(sorted(set(xs)))}
                for x in xs:
                    name = x if not 0 <= t < h else int(x == fixed.get(t))
                    obs.append((arr[t][x], order[x], name))
            histogram[tuple(obs)] += 1
        return histogram

    tests = changed = splits = full = 0
    for rows in ((0, 3, 6), (2, 5, 8), (0, 1, 2), (6, 7, 8),
                 (1, 2, 3), (1, 3, 5), (0, 4, 8), (1, 4, 7)):
        if min(rows) >= 1 and max(rows) < h-1:
            assert hist(rows, rows, arrays(rows, a)) == hist(rows, rows, arrays(rows, b))
            full += 1
        for prefer in (a, b):
            old = arrays(rows, prefer)
            for kept in combinations(rows, 2):
                new = arrays(kept, b if prefer == a else a)
                assert hist(rows, kept, old) == hist(rows, kept, new)
                tests += 1
                changed += int(any(new[t] != old[t] for t in new))
                splits += int(max(rows[1]-rows[0], rows[2]-rows[1]) <= 3
                              and kept[1]-kept[0] > 3)
    assert hist((0, 1, 2), (0,), {-1: a, 0: a, 1: a}) != hist(
        (0, 1, 2), (0,), {-1: a, 0: b, 1: b})
    print("free triples, deletions, changed arrays, component splits", full, tests, changed, splits)


if __name__ == "__main__":
    sums()
    paths()
    packets()
