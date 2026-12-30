"""Check the row-only price threshold, including endpoint and hidden ties."""
from itertools import combinations, product
from availability import plan, point
from paired import assignments, out


def losses():
    inside = 0
    outside = 0
    for d in range(1, 7):
        for a in range(-2, 3*d+3):
            if not 0 < a < 3*d:
                for flags in product(range(4), repeat=3):
                    prices = [d*f-a for f in flags]
                    values = [sum(x*c for x, c in zip(bits, prices))
                              for bits in product((0, 1), repeat=3)]
                    assert sorted((0, sum(prices))) == [min(values), max(values)]
                    for endpoint in (min(values), max(values)):
                        assert values.count(endpoint) == 2**prices.count(0)
                    outside += 1
                continue
            l = max(0, d-a)
            slope = 3*d-a-3*l
            for f in range(4):
                for x in (0, 1):
                    sheared = (d*f-a)*x-l*f
                    cost = slope*f-3*sheared
                    assert cost >= (f if x == 0 else 3-f)
                    assert (cost == 0) == (f == 3*x)
                    for bad in range(max(0, f-1), 4):
                        assert (3*d+1)*bad-3*sheared >= bad
                        inside += 1
                    if f <= 1:
                        expected = (x == 0 if f == 0 else
                                    (d-a)*(2*x-1) >= 0)
                        assert (sheared == 0) == expected
    print("active and inactive price checks", inside, "endpoint fibers", outside)


def charts():
    # All m=36 labels are available, but the scalar only reads the first 34.
    m, n, k = 36, 3, 34
    ports = [(3*i+1, i) for i in range(12)]
    edges = list(combinations(range(n+1), 2))
    ext = dict(zip(edges, zip(ports[::2], ports[1::2])))
    spec = plan(n, m, ext)
    groups = spec[0]
    active = {i for g in groups for i in g}
    assert active == set(range(12, k))
    tests = 0
    fibers = set()
    baseline = {}
    for word in product((0, 1), repeat=6):
        switches = {e for e, on in zip(edges, word) if on}
        for x in assignments(n):
            row = point(m, ext, spec, x, switches)[0]
            f = [sum(row[out(3*i+j, i)] for j in range(3)) for i in range(k)]
            assert all(f[i] <= 1 for i in range(12))
            assert all(f[i] == 3*int(h == 0 or h in x)
                       for h, group in enumerate(groups) for i in group)
            for d, a in ((3, 1), (3, 3), (2, 3), (3, 6), (3, 8)):
                prices = [d*t-a for t in f]
                height = sum(max(0, c) for c in prices)
                sheared = height - max(0, d-a)*sum(f)
                expected = (3*d-a-3*max(0, d-a))*sum(f[i]//3 for i in active)
                assert sheared == expected
                assert baseline.setdefault((frozenset(x), d, a), sheared) == sheared
                multiplicity = 2**(m-k+prices.count(0))
                assert multiplicity == 2**(m-k+(sum(f[:12]) if a == d else 0))
                fibers.add(multiplicity)
                tests += 1
    print("switched records", tests, "extreme raw multiplicities", min(fibers), max(fibers))
    assert min(fibers) == 4 and max(fibers) == 2**14


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    losses()
    charts()
