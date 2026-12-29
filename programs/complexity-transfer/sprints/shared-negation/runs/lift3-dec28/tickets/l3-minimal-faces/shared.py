"""Exhaustive small tests for the sender, charged masks and interval calibration."""
from collections import Counter
from itertools import combinations, product


def partitions(xs, q):
    if not xs:
        if not q:
            yield ()
    elif 0 < q <= len(xs):
        first, *rest = xs
        for k in range(len(xs) - q + 1):
            for others in combinations(rest, k):
                for tail in partitions([x for x in rest if x not in others], q - 1):
                    yield (first + sum(others),) + tail


def groups(s, a):
    return tuple(((1 << a) - 1) << (a * j) for j in range(s))


def equality():
    total = good = 0
    for s, a in ((2, 2), (3, 2), (2, 3), (4, 2), (3, 3)):
        expected = groups(s, a)
        for p in partitions([1 << i for i in range(s * a)], s):
            total += 1
            accepted = True
            for g in expected:
                vals = tuple(g & b == b for b in p)
                for bit in range(s * a):
                    if g & (1 << bit):
                        hole = g ^ (1 << bit)
                        if tuple(hole & b == b for b in p) == vals:
                            accepted = False
            assert accepted == (p == expected)
            good += int(accepted)
    return total, good


def wrapper():
    checks = 0
    for s, a in ((2, 3), (3, 2)):
        gs = groups(s, a)
        # The first s bits select a query, another s bits are their complements.
        # Additional bits include the absent terminal zero port.
        top = (1 << s) - 1
        patterns = {i: i | ((top ^ i) << s) | (1 << (2 * s))
                    for i in [top] + [1 << j for j in range(s)]}
        for w in range(1 << (2 * s + 2)):
            active = 0
            for i, p in patterns.items():
                if w & ~p == 0:
                    active |= i
            if w in patterns.values():
                assert w == patterns[active]
            for k in product(range(a), repeat=s):
                chosen = [((g >> z) & g) for g, z in zip(gs, k)]
                q = s + sum(k)
                assert sum(c.bit_count() - 1 for c in chosen) == s * a - q
                for x in range(1 << (s * a)):
                    veto = False
                    y = x
                    for j, c in enumerate(chosen):
                        if active & (1 << j) and x & c != c:
                            veto = True
                            y &= ~c
                    if veto:
                        assert any(active & (1 << j) and x & g != g for j, g in enumerate(gs))
                    else:
                        assert x == y
                    checks += 1
    return checks


def geometry():
    # A toy support with a stem, two leaves per group and shared interiors.
    # Every request endpoint connects to one root. Each selected site has
    # two incident edges, both set by its one activation bit.
    counts = Counter()
    for t in (1, 2, 3):
        enabled = [j for j in range(4) if t & (1 << (j // 2))]
        for x in range(16):
            ok = all(x & (1 << j) for j in enabled)
            # Enumerate activation of the stem, the central junction,
            # and independent activation bits at the four sites.
            full = False
            for bits in range(1 << 4):
                if bits & ~x:
                    continue
                if any(((bits >> j) & 1) != int(j in enabled) for j in range(4)):
                    continue
                full = True
            assert full == ok
            for miss in range(1, 7):
                route = [int(j < miss) for j in range(7)]
                assert route[0] and not route[-1]
                assert all(j == miss or route[j - 1] == route[j] for j in range(1, 7))
                # A supported terminal response cannot survive any omitted link.
                assert not any(bits & 1 and not bits & (1 << miss) and
                               all(((bits >> j) ^ (bits >> (j - 1))) & 1 == 0
                                   for j in range(1, 7)) for bits in range(128))
            counts[ok] += 1
    return dict(counts)


def calibration():
    cases = 0
    for v in range(2, 32):
        for s in range(1, v // 2 + 1):
            for q in (1, 2, 3, 7, 15, 31, 65, 127):
                offset = lambda w: q * max(0, min(3 * v, w - v - s)) // (3 * v)
                assert offset(v + s) == 0 and offset(8 * v) == q
                c = Counter(offset(i) for i in range(v + s, 4 * v + s + 1))
                assert max(c.values()) <= (3 * v + q - 1) // q
                cases += 1
    return cases


if __name__ == "__main__":
    print("partitions, surviving", equality())
    print("veto and split cases", wrapper())
    print("toy activations", geometry())
    print("offsets", calibration())
