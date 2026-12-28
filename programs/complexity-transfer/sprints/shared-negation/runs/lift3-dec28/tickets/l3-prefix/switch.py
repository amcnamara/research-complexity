"""Finite tests for switch.md. The four-OR factor alone is easy."""
from collections import defaultdict


def selector(rank, k):
    # One true flag routed according to the selected split per level.
    prefix = 0
    for shift in reversed(range(k)):
        bit = rank >= 4 * ((2*prefix+1) << shift)
        prefix = 2*prefix + int(bit)
    assert prefix == rank // 4
    return prefix


def toy(n, m):
    # C_n squared, charge at vertex 0, singleton groups.
    assert n > 8*m and n > 4
    edges = [(u, (u + step) % n) for step in (1, 2) for u in range(n)]
    star = defaultdict(list)
    for e, (u, v) in enumerate(edges):
        star[u].append(e)
        star[v].append(e)
    assert all(len(star[v]) == 4 for v in range(n))
    controls = [edges.index((2*i, 2*i+1)) for i in range(4*m)]
    D = 4*n
    k = n.bit_length()
    q = 1 << (k-2)
    assert m < q
    r0 = 4*(2*q-1)+2
    pool = [(u, e) for u in range(8*m, n) for e in star[u]]
    assert 0 <= D-r0 <= len(pool)
    pins = dict.fromkeys(pool[:D-r0], 0)

    def bit(u, e, z):
        return (z >> star[u].index(e)) & 1

    def image(words):
        fixed = pins.copy()
        good = {}
        bad = []
        for i, w in enumerate(words):
            for t in range(4):
                e = controls[4*i+t]
                a, b = (w >> (2*t)) & 1, (w >> (2*t+1)) & 1
                u, v = edges[e]
                if not a:
                    fixed[u, e] = 0
                if not b:
                    fixed[v, e] = 1
                if a or b:
                    good[e] = 1-b
                else:
                    bad.append(e)
        rank = 0
        for u in range(n):
            enabled = [z for z in range(16) if all(
                fixed.get((u, e), bit(u, e, z)) == bit(u, e, z)
                for e in star[u])]
            # A coordinate subcube with affine dimension log2(cardinality).
            assert len(enabled) in (1, 2, 4, 8, 16)
            rank += len(enabled).bit_length()-1
            if not bad:
                row = sum(good.get(e, 0) << j for j, e in enumerate(star[u]))
                assert row in enabled
            else:
                e0 = bad[0]
                target = edges[e0][1]  # the end requiring 1
                # Offset path from charge 0 to target. Slope 1 only on e0.
                for z in enabled:
                    parity = sum((e < target) ^
                                 (e == e0 and bit(u, e, z)) for e in star[u])
                    assert parity % 2 == (u == 0)
        return not bad, selector(rank, k)

    start = image([255]*m)[1]
    assert start == 2*q-1
    cases = 0
    for i in range(m):
        answers = [image([170]*i + [w] + [255]*(m-i-1)) for w in range(256)]
        high = max(p for ok, p in answers if not ok)
        low = max(p for ok, p in answers if ok and p < high)
        assert high == start-i and low == high-1
        assert answers[170] == (True, low)
        assert low // q == high // q == 1
        cases += len(answers)
    return cases


def sweep():
    counts = 0
    for D in range(8, 4097):
        k = (D//4).bit_length()
        p = (1 << (k-1))-1
        r = 4*p+2
        assert D//3 <= r <= D
        for j in range(1, k+1):
            q = 1 << (k-j)
            for i in {0, q//2, q-1}:
                assert selector(r-4*i, k) == p-i
                assert selector(r-4*i-2, k) == p-i
                assert (p-i)//q == (1 << (j-1))-1
                counts += 1
    return counts


if __name__ == "__main__":
    print(toy(36, 3), "four-OR words at reached exteriors")
    print(sweep(), "padded selector and prefix cases")
