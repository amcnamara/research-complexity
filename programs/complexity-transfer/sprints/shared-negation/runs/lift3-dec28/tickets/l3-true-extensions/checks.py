"""Exhaust fixed six-position examples of the sign, fact and image arguments."""
from itertools import combinations, product

H = (1, 2, 4, 3, 5, 6)
all_bits = range(64)
picks = [(i, j) for i in range(6) for j in range(i + 1, 6)]


def coords(u):
    return [i for i in range(6) if u >> i & 1]


def value(u, cols=H):
    v = 0
    for i in coords(u):
        v ^= cols[i]
    return v


def row(v, cols=H):
    return sum(((v & a).bit_count() & 1) << i for i, a in enumerate(cols))


words = [u for u in all_bits if value(u) == 0]
assert len(words) == 8
assert min(u.bit_count() for u in words if u) == 3


def restrictions():
    """All bands from 6 through 8 permissions, including malformed pairs."""
    trials = []
    for i, j in picks:
        kept = 63 ^ (1 << i) ^ (1 << j)
        table = {u & kept: u for u in words}
        assert len(table) == 8
        trials.append((kept, table))
    count = [0] * 5
    for opts in product(range(4), repeat=6):
        if sum(a.bit_count() for a in opts) not in (6, 7, 8):
            continue
        count[0] += 1
        enabled = [u for u in all_bits if all(
            a >> ((u >> i) & 1) & 1 for i, a in enumerate(opts))]
        both = sum((a == 3) << i for i, a in enumerate(opts))
        one = sum((a == 2) << i for i, a in enumerate(opts))
        expected = bool(set(enabled).intersection(words))
        # Only off-omission evaluations with no double need a true projection.
        by_trial = all(opts) and all(
            both & kept or table.get(one & kept, 0) in enabled
            for kept, table in trials)
        assert by_trial == expected
        count[1 + expected] += 1
        for cols in (H, (1, 1, 1, 2, 2, 0), (0,) * 6):
            has_zero = any(value(u, cols) == 0 for u in enabled)
            fails = 0
            for v in range(8):
                allowed = {0}
                for a, col in zip(opts, cols):
                    vals = set()
                    if a & 1:
                        vals.add(0)
                    if a & 2:
                        vals.add((v & col).bit_count() & 1)
                    allowed = {b ^ c for b in allowed for c in vals}
                fails += 0 not in allowed
            assert (fails == 0) == has_zero
            if enabled and not has_zero:
                diffs = {value(u, cols) ^ value(enabled[0], cols) for u in enabled}
                assert 2 * fails * len(diffs) == 8
                count[3] += 1
        # Second placement, with no dummies. A double is sufficient by itself.
        accepts = bool(both) or any((u & one).bit_count() % 2 for u in words)
        assert accepts == (bool(both) or one not in {row(x) for x in range(8)})
        count[4] += accepts
    assert all(count)
    print("band, first negative/positive, rank equalities, second positive", count)


def facts():
    """Check witnesses with loss, extra directions and asymmetric masks."""
    t = 2
    samples = 0
    side = [0, 0, 0]
    mask_tests = [(63, 63), (62, 63), (63, 60), (7, 59), (21, 42)]
    # Use explicit one- and two-dimensional requests and a possible extra bit.
    for a, c in [(1, 2), (3, 48), (63, 0), (63, 1), (62, 34), (7, 56)]:
        for ref in (0, 1, words[-1]):
            def direction(u):
                return (u, value(u & ref))
            D = {direction(u) for u in (0, a, c, a ^ c)}
            for r, extra in [(0, (0, 0)), (1, (0, 0)), (0, (0, 1)),
                             (0, (1, 0)), (0, (31, 7))]:
                R = {(0, 0), extra}
                G = [(v, (v[0] ^ e[0], v[1] ^ e[1])) for v in D for e in R]
                for allow0, allow1 in mask_tests:
                    truth, middle = [], []
                    for y in all_bits:
                        allowed = (~y & allow0) | (y & allow1)
                        V = [(v, u) for v, (u, z) in G
                             if not u & ~allowed and value(y & u) == z]
                        need = len(D)
                        def enough(mask):
                            return len({v for v, u in V if not u & ~mask}) * (1 << r) >= need
                        ok = enough(63)
                        small = any(enough(63 ^ (1 << i) ^ (1 << j)) for i, j in picks)
                        assert not small or ok
                        if ok:
                            assert len(V) * (1 << r) * len(R) >= len(G)
                        mid = any(t <= u.bit_count() <= 6 - t for _, u in V)
                        if ok and not small:
                            # Test the large-union step directly.
                            assert any(u.bit_count() >= t for _, u in V)
                            if not mid:
                                assert sum(u.bit_count() > 6 - t for _, u in V) * 2 >= len(V)
                        truth.append(ok)
                        middle.append(mid)
                    for x in words:
                        if not truth[x]:
                            continue
                        if middle[x]:
                            side[2] += 1
                            continue
                        changes = sum(not truth[x ^ (1 << i)] for i in range(6))
                        has_light = len({v for v, (u, z) in G if u.bit_count() < t
                                         and not u & ~((~x & allow0) | (x & allow1))
                                         and value(x & u) == z}) * (1 << r) >= len(D)
                        if has_light:
                            assert changes <= 2 * t
                            side[0] += 1
                        else:
                            # Count the universally used positions on the large coset.
                            heavy = [u for v, (u, z) in G if u.bit_count() > 6 - t
                                     and not u & ~((~x & allow0) | (x & allow1))
                                     and value(x & u) == z]
                            assert heavy
                            universal = [i for i in range(6) if all(u >> i & 1 for u in heavy)]
                            assert len(universal) >= 6 - 2 * t
                            assert sum(truth[x ^ (1 << i)] for i in universal) <= r + len(R) - 1
                            side[1] += 1
                    samples += len(truth)
    assert all(side)
    print("facts, light/heavy/excluded center cases", samples, side)


def images():
    """At the second placement, enumerate all subspaces in four dimensions."""
    spaces = {frozenset({0})}
    for a in range(1, 16):
        spaces |= {s | {a ^ b for b in s} for s in spaces}
    assert len(spaces) == 67
    total = hits = 0
    for x in range(8):
        labels = [a | (((a & x).bit_count() & 1) << 3) for a in H]
        graph = {value(u, labels) for u in all_bits}
        assert len(graph) == 8 and 8 not in graph
        for ker in spaces:
            singleton = {a ^ b for a in graph for b in ker}
            assert (len(singleton) < 16) == ker.issubset(graph)
            hits += len(singleton) < 16
            for j in all_bits:
                if j.bit_count() not in (2, 3, 4):
                    continue
                left = {value(u & j, labels) for u in all_bits}
                right = {value(u & ~j, labels) for u in all_bits}
                a = {z ^ b for z in left for b in ker}
                b = {z ^ c for z in right for c in ker}
                assert len(a & b) >= len(left & right)
                total += 1
    for ker in spaces:
        mass = sum(all(((v & x).bit_count() & 1) == (v >> 3) for v in ker)
                   for x in range(8))
        assert mass * len(ker) <= 8
    print("quotient kernels, separating incidences, intersection comparisons",
          len(spaces), hits, total)


if __name__ == "__main__":
    restrictions()
    facts()
    images()
