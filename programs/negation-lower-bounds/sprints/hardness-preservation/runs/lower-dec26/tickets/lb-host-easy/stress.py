"""Small exact tests of the boundary accounting, independent of HR hardness."""
from itertools import combinations, product
from math import comb


def extend(x, blocked, size, m):
    x = set(x)
    assert x.isdisjoint(blocked) and len(x) <= size
    for j in range(m):
        if len(x) == size:
            break
        if j not in blocked:
            x.add(j)
    assert len(x) == size
    return x


def boundary():
    # The last g coordinates are counted twice. Along the prefix chain the
    # whole rank-one run comes before these coordinates. The auxiliary bit
    # is OR of two disjoint triples. Each single pin leaves both outcomes.
    cases = 0
    for m, g, l, top in [(16, 1, 6, 9), (20, 2, 7, 12)]:
        d = 1
        terms = [set(range(3)), set(range(3, 6))]
        universe = set(range(m))
        extra = set(range(m - g, m))

        def rank(x):
            a = len(x) + len(extra & x)
            return (a >= l) + (a > top)

        def cut(x):
            return rank(x) == 2 or (rank(x) == 1 and any(t <= x for t in terms))

        assert [i for i in range(m + 1) if rank(set(range(i))) == 1] == list(range(l, top + 1))
        for pos in range(m):
            s = {pos}
            t = next(t for t in terms if not t & s)
            for group in combinations(sorted(universe - s), 2 * g + d + 1):
                w = set(group)
                x = extend(t | w, s, l + g, m)
                assert rank(x) == 1 and cut(x - s)
                assert rank((x - w) | s) == 0 and not cut((x - w) | s)
                # The opposite pair at the upper exterior.
                holes = {min(term - s, key=lambda p: (p not in w, p)) for term in terms}
                y = extend(s, w | holes, top - g, m)
                assert rank(y) == 1 and not cut(y)
                assert rank((y - s) | w) == 2 and cut((y - s) | w)
                cases += 1
    return cases


def simultaneous():
    # Exact maximum set an interpolant could ignore on an entire small cube.
    # By monotonicity it suffices to compare the two extremes on each fibre.
    m = 7
    universe = (1 << m) - 1
    checked = 0
    overlaps = 0
    for q in range(2, m):
        f = [x.bit_count() >= q for x in range(1 << m)]
        for i in range(m):
            s = 1 << i
            for ignored in range(1 << m):
                ok = all(not f[(x | ignored) & ~s] or f[(x & ~ignored) | s]
                         for x in range(1 << m))
                if ok:
                    # An actual interpolant is the largest required lower value.
                    val = [f[(x | ignored) & ~s] for x in range(1 << m)]
                    assert all(f[x & ~s] <= val[x] <= f[x | s] and
                               val[x] == val[x ^ ignored] for x in range(1 << m))
                    assert (ignored & universe).bit_count() <= 2
                    overlaps += ignored.bit_count() == 2 and bool(ignored & s)
                checked += 1
    assert overlaps
    return checked, overlaps


def paths():
    # Assign each leaf a label recording z of its coordinates.
    seen = 0
    for r, d in [(4, 4), (6, 5), (9, 4)]:
        positions = list(range(r + d))
        for z in range(1, d + 1):
            labels = set()
            for branch in product(range(r), repeat=d):
                p = []
                for index in branch:
                    choices = [x for x in positions if x not in p]
                    p.append(choices[(index + sum(p)) % len(choices)])
                labels.add(tuple(sorted(p[:z])))
            assert r**z * z**(d - z) <= (2*z)**d * len(labels)
            assert len(labels) <= comb(len(positions), z)
            seen += r**d
    return seen


if __name__ == "__main__":
    print("two-sided boundary pairs", boundary())
    print("ignored sets and nontrivial overlaps", simultaneous())
    print("adaptive paths", paths())
