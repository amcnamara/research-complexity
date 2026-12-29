"""Small binary controls for the dual relation and permutation arguments."""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random


def dot(x, y):
    return (x & y).bit_count() & 1


def span(rows):
    points = {0}
    for u in rows:
        points |= {x ^ u for x in points}
    return points


def dim(points):
    n = len(points)
    assert n and n & (n - 1) == 0
    return n.bit_length()-1


def equations(p, q):
    n = len(p)
    return [(1 << a) ^ (1 << (h*n + j))
            for h, indices in enumerate((p, q), 1) for j, a in enumerate(indices)]


def triple_masks(p, q):
    n = len(p)
    return [(1 << i) | (1 << (n+p.index(i))) | (1 << (2*n+q.index(i))) for i in range(n)]


def rank_test(p, q, shared, ports):
    """Compute the local relations twice, using both matching and report equations."""
    normals = span(equations(p, q))
    triples = triple_masks(p, q)
    visible = {0}
    for r in [[]] + ports:
        full = span(shared+r)
        use = full & normals
        assert use == {a for a in full if all(not dot(a, t) for t in triples)}
        visible = span(visible | use)
    return visible, normals


def patterns(forms, v):
    return tuple(dot(f, v) for f in forms)


def compare(p, q, shared, ports):
    visible, normals = rank_test(p, q, shared, ports)
    n = len(p)
    public = range(1 << (3*n))
    true = {v for v in public if not any(dot(a, v) for a in equations(p, q))}
    assert true == span(triple_masks(p, q))
    base = max(true)
    slice_words = {v for v in true if patterns(shared, v ^ base) == (0,)*len(shared)}
    compatible = {v for v in public if patterns(shared, v) == patterns(shared, base)}
    for r in ports:
        seen = {patterns(r, v) for v in slice_words}
        compatible &= {v for v in public if patterns(r, v) in seen}
    combined = span(visible | span(shared))
    predicted = {v for v in public if all(not dot(a, v ^ base) for a in combined)}
    assert compatible == predicted
    assert (visible == normals) == (compatible == slice_words)
    assert len(compatible) == len(slice_words) << (2*n-dim(visible))
    return dim(visible), len(compatible - slice_words)


def small():
    n = 2
    stats = Counter()
    bad = 0
    traces = set()
    for p, q in product(permutations(range(n)), repeat=2):
        for mask in range(1 << (3*n)):
            common = [mask]
            for gap in (1, 2, 3):
                ports = [[1 << i, 1 << ((i+gap) % (3*n))] for i in range(3*n)]
                r, extra = compare(p, q, common, ports)
                stats[r] += 1
                bad += extra
                traces.add((p, q, mask, gap))
            # A violation of the order of quantifiers gives perfect rank.
            tailored = [[a] for a in equations(p, q)]
            assert compare(p, q, common, tailored) == (2*n, 0)
    print("one group, two per half", len(traces), "rank counts", sorted(stats.items()),
          "extra compatible words", bad, "tailored", len(traces)//3)


def medium():
    n = 4
    dense = Random(729)
    ports = [[dense.randrange(1 << (3*n)) for _ in range(3)] for _ in range(16)]
    fixed = list(range(n))
    fixed_ports = [[a] for a in equations(fixed, fixed)]
    # The two half sums always survive, one independent equation per half.
    totals = [0, 0]
    for j, f in enumerate(equations(fixed, fixed)):
        totals[j//n] ^= f
    counts = [Counter() for _ in range(3)]
    for p, q in product(permutations(range(n)), repeat=2):
        m = triple_masks(p, q)
        assert span(totals) <= span(equations(p, q))
        for j, (shared, cones) in enumerate([([], fixed_ports), ([], ports),
                                            ([0b110101001010], ports)]):
            visible, _ = rank_test(p, q, shared, cones)
            counts[j][dim(visible)] += 1
        # Expose selected triples and verify that restriction preserves evenness.
        for deleted in combinations(m, 2):
            puncture = ((1 << (3*n))-1) ^ deleted[0] ^ deleted[1]
            for word in visible:
                assert all(not dot(word & puncture, t) for t in m)
    assert counts[0][2*n] == 1
    print("one group, four per half", [sorted(c.items()) for c in counts])


def shared_loss():
    # Four groups, two used positions per half. Omit the unused data coordinates.
    n, g = 2, 4
    rng = Random(26)
    common = [rng.randrange(1 << (3*n*g)) for _ in range(3)]
    ports = [[rng.randrange(1 << (3*n*g)) for _ in range(3)] for _ in range(10)]
    before = span(common)
    views = [span(common+v) for v in ports]
    charged = Counter()
    for names in product(product(permutations(range(n)), repeat=2), repeat=g):
        c, v = before, views
        spent, excess = 0, 0
        for i, (p, q) in enumerate(names):
            triples = [x << (i*3*n) for x in triple_masks(p, q)]

            def restrict(space):
                return {x for x in space if not any(dot(x, t) for t in triples)}

            def image(space):
                return {patterns(triples, x) for x in space}

            # One common rank drop and the losses on the residual quotients.
            loss = dim(image(c))
            assert loss == dim(c)-dim(restrict(c))
            spent += loss
            for s in v:
                charge = dim(image(s))-loss
                assert charge == dim(s)-dim(restrict(s))-loss >= 0
                excess += charge
            c, v = restrict(c), [restrict(s) for s in v]
        assert spent == dim(before)-dim(c)
        assert excess == sum(dim(x)-dim(y)-spent for x, y in zip(views, v, strict=True))
        charged[spent, excess] += 1
    print("four groups", sum(charged.values()), "shared and local losses", sorted(charged.items()))


if __name__ == "__main__":
    small()
    medium()
    shared_loss()
