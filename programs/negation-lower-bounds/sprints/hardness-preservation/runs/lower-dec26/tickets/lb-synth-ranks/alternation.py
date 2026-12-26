"""Check the finite path identities and the price-one majority counterexample."""

from itertools import combinations_with_replacement, product


def examine():
    words = range(4)
    left = (0, 0, 1, 1)
    right = (0, 1, 0, 1)
    tests = [left, right, (0, 0, 0, 1), (0, 1, 1, 1)]
    # Nonnegative integer counts from multisets of two tests, plus the empty list.
    zero = (0,)*4
    counts = {tuple(a+b for a, b in zip(t, u))
              for t, u in combinations_with_replacement(tests, 2)} | {zero}
    pairs = passed = negative = not_nested = 0
    for f in product(range(2), repeat=4):
        if min(f) == max(f):
            continue
        for t in (1, 3, 5):
            allowed = [[x for x in words if f[x] != i % 2] for i in range(t+1)]
            for middle in product(counts, repeat=t):
                pairs += 1
                v = [zero, *middle, zero]
                p = [0]
                for i, xs in enumerate(allowed):
                    p.append(p[-1]+min(v[i+1][x]-v[i][x] for x in xs))
                if t <= 3:
                    assert p[-1] == min(
                        sum(v[i][z[i-1]]-v[i][z[i]] for i in range(1, t+1))
                        for z in product(*allowed))
                if p[-1] <= 0:
                    continue
                passed += 1
                negative += min(p) < 0
                stops = []
                unordered = False
                for x in words:
                    raw = [c[x] >= a for c, a in zip(v, p)]
                    unordered |= any(l < r for l, r in zip(raw, raw[1:]))
                    assert raw[0] and not raw[-1]
                    j = raw.index(False)-1
                    assert 0 <= j <= t and j % 2 == f[x]
                    stops.append(j)
                not_nested += unordered
                assert all(stops[x] <= stops[y] for x, y in product(words, repeat=2)
                           if x & y == x)
                for i, xs in enumerate(allowed):
                    assert all((stops[x] >= i) == (stops[x] >= i+1) for x in xs)
    assert negative and not_nested
    print("function/list pairs", pairs, "passed", passed, "negative threshold", negative,
          "non-nested raw replies", not_nested)


def majority():
    words = range(8)
    wires = [tuple(x >> i & 1 for x in words) for i in range(3)]
    f = tuple(int(x.bit_count() >= 2) for x in words)
    tests = {(0,)*8, (1,)*8, *wires}
    for l, r in combinations_with_replacement(wires, 2):
        tests.add(tuple(a & b for a, b in zip(l, r)))
        tests.add(tuple(a | b for a, b in zip(l, r)))
    # Three times the gap on the repeated pair of uniform layer laws.
    gaps = [sum(g[x] for x in words if x.bit_count() == 2) -
            sum(g[x] for x in words if x.bit_count() == 1) for g in tests]
    assert (max(gaps), min(gaps)) == (1, 0)
    assert all(sum(w[x] for w in wires) >= 2 for x in words if f[x])
    assert all(sum(w[x] for w in wires) <= 1 for x in words if not f[x])
    chains = 0
    for a, b, c in product(tests, repeat=3):
        if all(a[i] >= b[i] >= c[i] for i in words):
            chains += 1
            assert any(a[i]-b[i]+c[i] != f[i] for i in words)
    print("price-one tests", len(tests), "nested triples", chains,
          "maximum forward numerator", max(gaps))


if __name__ == "__main__":
    examine()
    majority()
