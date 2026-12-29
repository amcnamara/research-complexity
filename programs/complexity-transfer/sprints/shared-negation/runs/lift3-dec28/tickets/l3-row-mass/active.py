"""Finite structural controls for the joint count. Only the standard library."""
from functools import lru_cache
from itertools import product, combinations
from random import Random


@lru_cache(None)
def affine(xs):
    # Generate the affine span by translations about an enabled point.
    if not xs:
        return xs
    a = min(xs)
    out = {a}
    for b in xs:
        out.update([v ^ b ^ a for v in out])
    return frozenset(out)


def mask(word, width):
    return frozenset(i for i in range(2**width) if (word >> i) & 1)


def rank(xs):
    if xs:
        assert affine(xs) == xs
        assert len(xs) == 1 << (len(xs).bit_length() - 1)
    return len(xs).bit_length()


def projections(xs):
    return {x // 2 for x in xs}, {x % 2 for x in xs}


def triangle(lists):
    # Coordinates on vertex i are the incoming and outgoing bits of a triangle.
    old = lists
    for _ in range(14):
        left, right = zip(*(projections(row) for row in old))
        new = tuple(frozenset(v for v in old[i]
                              if v // 2 in right[i - 1] and v % 2 in left[(i + 1) % 3])
                    for i in range(3))
        if old == new:
            return new
        old = new
    raise AssertionError("triangle fixed point")


edges = list(product(range(2), repeat=3))
stars = [tuple(2 * x[i - 1] + x[i] for i in range(3)) for x in edges]


def fits(lists, nodes):
    return any(all(row[i] in lists[i] for i in nodes) for row in stars)


def triangles():
    inputs = [mask(x, 2) for x in range(16)]
    cases = {}
    routed = bypassed = pairs = 0
    for raw in product(inputs, repeat=3):
        lists = tuple(map(affine, raw))
        y = triangle(lists)
        feasible = fits(lists, range(3))
        assert feasible == fits(y, range(3))
        local = all(fits(y, ab) for ab in combinations(range(3), 2))
        active = [len(projections(row)[1]) == 2 for row in y]
        large = sum(active) >= 2  # every singleton and pair is in the catalogue
        total = sum(map(rank, y)) if large else 0
        cases[raw] = y, total, feasible, large
        assert feasible == (local and (not large or fits(y, range(3))))
        if not raw[0] or not local:
            continue
        for charged, ref in product(edges, repeat=2):
            a = q = 0
            for i, row in enumerate(y):
                if not large:
                    continue
                inc = (i - 1, i)
                a += 1 + sum(active[e] and charged[e] for e in inc)
                valid = [(v // 2, v % 2) for v in row]
                q += max([0] + [
                    1 + sum(active[e] and charged[e] and bit == ref[e]
                            for bit, e in zip(value, inc))
                    for value in valid
                    if all(charged[e] or bit == ref[e] for bit, e in zip(value, inc))])
            assert 0 <= q <= a
            if q == a:
                assert feasible
                routed += 1
            elif not feasible:
                bypassed += 1
    for raw, (y, total, feasible, large) in cases.items():
        for i in range(3):
            for bit in raw[i]:
                smaller = list(raw)
                smaller[i] = raw[i] - {bit}
                small, new_total, ok, marked = cases[tuple(smaller)]
                assert all(b <= a for b, a in zip(small, y))
                assert new_total <= total and marked <= large
                if ok:
                    assert feasible
                    if not large:
                        assert new_total == total == 0
                    pairs += 1
    return len(cases), routed, bypassed, pairs


def signs():
    lists = sorted({affine(mask(x, 3)) for x in range(256)}, key=len)
    count = 0
    for xs in lists:
        for z in range(8):
            witnesses = {i for i in range(5)
                         if any(rank(affine(frozenset(s))) == i and
                                z not in affine(frozenset(s))
                                for s in combinations(xs, i))}
            for other in range(5):
                total = rank(xs) + other
                recovered = any(other + i >= total for i in witnesses)
                assert recovered == (z not in xs)
                count += 1
    decodes = 0
    for b, r, t in product(range(1, 9), range(16), range(18)):
        s = b * r + t
        assert [(i, s - b * i) for i in range(r + 1) if 0 <= s - b * i <= t] == [(r, t)]
        decodes += 1
    return len(lists), count, decodes


def gadgets():
    # b,l,r in the probe. The source fixes b to one.
    before = frozenset(range(4))
    after = before - {3}
    assert affine(after) == before
    failed = frozenset(v for v in range(8) if v.bit_count() % 2 == 0)
    repaired = failed | {4}
    layers = [frozenset(x - 4 for x in affine(xs) if x >= 4)
              for xs in (repaired, failed)]
    assert layers == [before, {1, 2}]
    assert all(projections(x) == ({0, 1}, {0, 1}) for x in layers)
    assert any(v in repaired for v in (4, 7)) and all(v not in failed for v in (4, 7))
    probe = len(repaired) - len(failed) + len(layers[0]) - len(layers[1]) + 5
    pinned = frozenset({0, 1})
    pin = 2 * (len(before) - len(pinned) + len(affine(before)) - len(affine(pinned)))
    delta = 2 * (rank(before) - rank(pinned))
    assert (probe, pin, delta) == (8, 8, 2)

    # The second interface in alternation.md. Only the equal-bit
    # continuation of the loop can participate in a common row.
    for t in range(2):
        local = [x for x in product(range(2), repeat=3) if sum(x) % 2 == t]
        assert all({x[i] for x in local} == {0, 1} for i in range(3))
        assert {a for a, l, r in local if l == r} == {t}
    wins = crossings = 0
    for w, b, H in product(range(1, 29), range(2, 14), range(8, 136)):
        T = 11
        target = b * ((H - pin) // w) + T - delta
        negs = [b * ((H - probe) // w) + T]
        # Overestimate all hard failures and unpinned trial positives.
        negs.extend(b * (h // w) + T for h in range(H - 8 + 1))
        positives = [target] + [b * (h // w) + T for h in range(H + 1)]
        assert max(negs) == target + 2
        assert max(x for x in positives if x < max(negs)) == target
        crossings += H // w != (H - 8) // w
        wins += 1
    return probe, pin, delta, wins, crossings


def dictionary(rows, n):
    def symbol(d, i):
        return (d >> (2 * i)) & 3

    def parity(d, i):
        return int(symbol(d, i) in (1, 2))

    patterns = {tuple(parity(d, i) for i in range(n)) for d in rows}
    keep = {}
    for i in range(n):
        lo = {r for r in patterns if not r[i]}
        hi = patterns - lo
        if lo and hi:
            keep[i] = int(len(hi) < len(lo))
            patterns = hi if keep[i] else lo
    assert len(patterns) == 1 and 2**len(keep) <= len(rows)
    c = next(iter(patterns))
    live = [d for d in rows if all(parity(d, i) == x for i, x in keep.items())]
    ref = live[0]
    # The high bit is the charged chord, the low bit the default cycle edge.
    for i in range(n):
        if i in keep:
            continue
        bad = 1 - c[i]
        assert not any(parity(d, i) == bad for d in live)
        new_pair = symbol(ref, i) ^ 2
        assert (new_pair.bit_count() % 2) == bad
        live = [d for d in live if (symbol(d, i) & 1) == (new_pair & 1)]
        assert ref in live
    return n - len(keep)


def patterns():
    rises = sum(dictionary(mask(word, 4), 2) for word in range(1, 65536))
    rng = Random(20261229)
    longer = sum(dictionary({rng.getrandbits(48) for _ in range(64)}, 24)
                 for _ in range(512))
    return 65535, rises, 512, longer


if __name__ == "__main__":
    for check in (triangles, signs, gadgets, patterns):
        print(check.__name__, check())
