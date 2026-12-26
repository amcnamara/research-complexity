"""Finite tests for ROOT. Only counts, Boolean identities and selector wires."""
from itertools import product
from math import comb, isqrt


def check_lengths():
    # Here log n and log log n are integers. Avoid all floating point decisions.
    cases = []
    for loglog in range(5, 11):
        logn = 1 << loglog
        n = 1 << logn
        m = logn**2 * loglog**3
        while any(m % d == 0 for d in range(2, isqrt(m) + 1)):
            m += 1
        w = isqrt(n // 8)
        q = comb(w, 2)
        j = (q // m).bit_length() - 1
        b = m * (2**j - 1)
        assert j >= 1 and 2 * (b + m) > q >= b + m
        assert 2 * b + q <= 3 * q and 16 * q <= n
        assert 8 * w**2 <= n < 8 * (w + 1)**2
        # Force X high, Y low, then translate either endpoint of the graph.
        assert b + q <= n // 2 <= b + (n - 2 * b - q)
        d = 1
        while m ** (d + 1) <= n:
            d += 1
        assert m**d <= n < m ** (d + 1)
        cases.append((logn, j, d))
    return cases


def check_siblings():
    # A leaf stands for an entire seed output or the graph test.
    def tree(i):
        return (tree(i-1), tree(i-1), None) if i else None

    def paths(t):
        yield ()
        if t:
            for k, child in enumerate(t):
                for suffix in paths(child):
                    yield (k,) + suffix

    def value(t, path, kept, off):
        if not path:
            return kept
        i = path[0]
        other = [off[0], 1 - off[0]]
        other.insert(i, value(t[i], path[1:], kept, off[1:]))
        return int(sum(other) >= 2)

    count = 0
    for j in range(1, 7):
        t = tree(j)
        assert sum(1 for p in paths(t) if len(p) and p[-1] == 2) == 2**j - 1
        for path in paths(t):
            for bits in product(range(2), repeat=len(path)):
                for target in range(2):
                    assert value(t, path, target, bits) == target
                    count += 1
    return count


def check_graph_shift():
    count = 0
    for v in range(3, 10001):
        n = comb(v, 2)
        assert isqrt((8 * v**2) // 8) == v
        k = (v + 1) // 2
        for w in (4 * v, 4 * v + 1, 7 * v):
            cap = (w + 1) // 2
            a = cap - k
            b = w - v - a
            assert a + 1 < cap and cap - a == k
            base, free = comb(a, 2) + a * v, a * b
            mid = comb(w, 2) // 2
            assert base + n == comb(a + v, 2)
            assert base + free == comb(w, 2) - comb(w - a, 2)
            for start in range(n + 1) if v <= 64 else (0, n):
                z = mid - start - base
                assert 0 <= z <= free and start + base + z == mid
                count += 1
    return count


def check_guards():
    count = 0
    for m in range(1, 13):
        for u, t in product(range(m+1), range(18)):
            for d in range(1, m+3):
                for a in range(max(0, u+t-d+1), u+t+1):
                    # Off-interval answers can be arbitrary. No exposed
                    # answer is off its interval, and at least one is exposed.
                    exposed = [s for s in range(m+1) if s <= u and a <= s+t]
                    assert u in exposed and all(s <= u < s+d for s in exposed)
                    if d == 1:
                        assert exposed == [u]
                    count += 1
    return count


def check_frozen():
    # The frozen wire sequence can be arbitrary after a first mismatch.
    count = 0
    for q in range(7):
        words = list(product((False, True), repeat=q))
        for true, cut in product(words, repeat=2):
            length = next((i+1 for i in range(q) if true[i] != cut[i]), q)
            for tail in product((False, True), repeat=q-length):
                frozen = true[:length] + tail
                acc = True
                for x, y in zip(reversed(frozen), reversed(cut)):
                    acc = (x and acc) if y else (x or acc)
                assert acc == (true >= cut)
                count += 1
    return count


def check_pairs():
    count = 0
    for k, hsize in product(range(1, 18), (1, 2, 4, 8, 16)):
        for r, h in product(range(k), range(hsize)):
            active = [[] for _ in range(k + hsize - 1)]
            for i, j in product(range(k), range(hsize)):
                if r >= i and h >= j:
                    active[i+j].append((i, j))
            assert all(bool(pairs) == (ell <= r+h)
                       for ell, pairs in enumerate(active))
            assert active[r+h] == [(r, h)]
            count += 1
    return count


def check_selector():
    # A shared NOT at each level. Pad the right side with impossible indices.
    cases = 0
    for size in range(1, 130):
        for true_sum in range(size):
            depth = (size - 1).bit_length()
            flags = [True]
            for layer in range(depth):
                step = 1 << (depth - layer - 1)
                high = any(flag and (2*i + 1)*step <= true_sum
                           for i, flag in enumerate(flags))
                low = not high
                flags = [flag and side for flag in flags for side in (low, high)]
                assert sum(flags) == 1
            assert flags[true_sum] and sum(flags) == 1
            cases += 1
    return cases


if __name__ == "__main__":
    print("log n, j, D", check_lengths())
    print("path assignments", check_siblings())
    print("HC translations", check_graph_shift())
    print("enabled sets", check_guards())
    print("frozen comparisons", check_frozen())
    print("rank pairs", check_pairs())
    print("selector paths", check_selector())
