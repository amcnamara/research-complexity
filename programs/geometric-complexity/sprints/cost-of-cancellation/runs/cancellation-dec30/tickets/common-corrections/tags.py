"""Every nonempty subfamily of the two-cell, three-length table."""
from itertools import product


def rank(rows):
    pivots = {}
    for row in rows:
        for k, u in pivots.items():
            if row[k]:
                row = [x * u[k] - y * row[k] for x, y in zip(row, u)]
        k = next((i for i, x in enumerate(row) if x), None)
        if k is not None:
            pivots[k] = row
    return len(pivots)


def test():
    n, p = 2, 3
    universe = list(product(range(1, p + 1), repeat=n))
    families = references = pairs = 0
    for d in range(1, p):
        for mask in range(1, 1 << len(universe)):
            family = [v for k, v in enumerate(universe) if mask >> k & 1]
            families += 1
            tests = list(product(range(n), range(1, d + 1)))
            cols = list(product(family, range(n)))
            need = sum(len({min(v[a], d + 1) for v in family}) - 1 for a in range(n))
            for ref in family:
                references += 1
                active, raw = [], []
                for a, l in tests:
                    ref_pos = ref[a] > l
                    f, g = [], []
                    for v, j in cols:
                        c = 3 * (a == j) - 2
                        plus = c * (v[a] > l)
                        minus = -c * (v[a] <= l)
                        # Passed and complementary forms at the two strict slots.
                        r, s = (c - plus, minus) if ref_pos else (plus, -c - minus)
                        assert r + s == 0
                        pairs += 1
                        f.append(r)
                        g.append(plus)
                    active.append(f)
                    raw.append(g)
                    if any(f):
                        for j in range(n):
                            assert any(f[j::n]) and 0 in f[j::n]
                assert rank(active) == need <= rank(raw)
    print(f"{families} families by threshold budget, {references} references, "
          f"{pairs} opposite-slot balances")


if __name__ == "__main__":
    test()
