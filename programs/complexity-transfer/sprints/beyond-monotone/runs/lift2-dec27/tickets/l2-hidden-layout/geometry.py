"""Small incidence, projection and covering checks. Standard library only."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from regions import partitions


def support(vertices, edges):
    return {v: sum(1 << i for i, e in enumerate(edges) if v in e) for v in vertices}


def subs(mask):
    x = mask
    while True:
        yield x
        if not x:
            return
        x = (x - 1) & mask


def components(vertices, edges, chosen):
    groups = [{u} for u in vertices]
    for i, (u, v) in enumerate(edges):
        if chosen & (1 << i):
            a = next(s for s in groups if u in s)
            b = next(s for s in groups if v in s)
            if a is not b:
                a.update(b)
                groups.remove(b)
    return groups


def projections(n, edges):
    vertices = range(n)
    inc = support(vertices, edges)
    even = [x for x in range(1 << len(edges))
            if all(not (x & inc[u]).bit_count() % 2 for u in vertices)]
    checked = 0
    for cells in partitions(n):
        cross = 0
        for c in cells:
            edge_cut = 0
            for u in vertices:
                if c >> u & 1:
                    edge_cut ^= inc[u]
            cross |= edge_cut
        internal = ((1 << len(edges)) - 1) ^ cross
        groups = components(vertices, edges, internal)
        dim = cross.bit_count() - len(groups) + 1
        histogram = Counter(x & cross for x in even)
        assert len(histogram) == 1 << dim and len(set(histogram.values())) == 1
        checked += 1
    print("cycle projection vertices", n, "even sets", len(even), "partitions", checked)
    return even


def masks():
    # A complete graph of order four and a triangle outside a cubic pentagonal prism.
    small = list(combinations(range(4), 2))
    even = projections(4, small)
    projections(6, [(i, j) for i in range(3) for j in range(3, 6)])
    triangle = [(4, 5), (5, 6), (4, 6)]
    core = [(i+a, (i+1) % 5+a) for i in range(5) for a in (7, 12)]
    core.extend((i+7, i+12) for i in range(5))
    edges = small + triangle + core + list(zip([0, 1, 2, 3, 4, 4, 5, 5, 6, 6], range(7, 17)))
    n = 17
    inc = support(range(n), edges)
    assert all(v.bit_count() == 4 for v in inc.values())
    split = 7 << 6
    full = (1 << len(edges)) - 1
    targets = set()
    minimum = Fraction(4)
    deterministic = 0
    for removed in even:
        main = full ^ split ^ removed
        assert len(components(range(n), edges, main)) == 1
        assert all((mask & main).bit_count() in (2, 4) for mask in inc.values())
        # All small-side cuts and all possible constant local linear forms.
        cut = 0
        for i in range(1, 1 << n):
            cut ^= inc[(i & -i).bit_length()-1]
            width = (i ^ (i >> 1)).bit_count()
            smallside = min(width, n-width)
            count = (cut & main).bit_count()
            if count * minimum.denominator < minimum.numerator * smallside:
                minimum = Fraction(count, smallside)
        relations = []
        for u, star in inc.items():
            rows = [a for a in subs(star)
                    if (a & main).bit_count() % 2 == (u == 7) and not (a & split).bit_count() % 2]
            assert len(rows) == (4 if star & split else 8)
            labels = {}
            for s in subs(star):
                values = {(s & a).bit_count() % 2 for a in rows}
                if len(values) == 1:
                    assert not s.bit_count() % 2  # no mask can determine just one edge
                    labels[s] = next(iter(values))
            relations.append(labels)
        size = 1
        for r in relations:
            size *= len(r)
        deterministic += size
        # Search exactly the matching labels by extending one vertex at a time.
        live = {(0, 0)}
        fixed = 0
        for u, labels in enumerate(relations):
            live = {(s | t, rhs ^ b) for s, rhs in live for t, b in labels.items()
                    if not (s ^ t) & inc[u] & fixed}
            fixed |= inc[u]
        odd = {s for s, rhs in live if rhs}
        assert odd == {main, main | split}
        assert all(len(components(range(n), edges, s)) == 1 for s in odd)
        assert not odd & targets
        targets.update(odd)
    print("host", n, "edges", len(edges), "words", len(even), "odd masks", len(targets),
          "deterministic choices", deterministic, "minimum primary expansion", minimum)


def nets():
    # All connected induced sets of a 12-vertex four-regular graph.
    n = 12
    adjacency = [{(i+d) % n for d in (-2, -1, 1, 2)} for i in range(n)]
    def ball(s, u, r):
        visited = {u}
        for _ in range(r):
            visited.update(set.union(*(adjacency[v] for v in visited)) & s)
        return visited
    tested = multi = 0
    for mask in range(1, 1 << n):
        s = {i for i in range(n) if mask >> i & 1}
        if ball(s, min(s), n) != s:
            continue
        # Actual edge expansion, including all cuts of the smaller side.
        h = Fraction(4)
        for t in subs(mask):
            if not t or 2*t.bit_count() > len(s):
                continue
            side = {v for v in s if t >> v & 1}
            d = sum(len((adjacency[v] & s) - side) for v in side)
            if d * h.denominator < h.numerator * len(side):
                h = Fraction(d, len(side))
        for r in (1, 2):
            centers = []
            covered = set()
            for v in sorted(s):
                if v not in covered:
                    centers.append(v)
                    covered |= ball(s, v, 2*r)
            assert covered == s
            assert (len(centers)-1)*(1+h/4)**r <= len(s)
            linked = {centers[0]}
            seed = set(linked)
            while len(linked) < len(centers):
                for u in sorted(set(centers)-linked):
                    front = [[u]]
                    for _ in range(4*r+1):
                        front = [p+[v] for p in front for v in adjacency[p[-1]] & s if v not in p]
                        found = next((p for p in front if p[-1] in linked), None)
                        if found:
                            break
                    if found:
                        seed.update(found)
                        linked.add(u)
                        break
                else:
                    raise AssertionError("disconnected quotient")
            assert len(seed) <= 1+(4*r+1)*(len(centers)-1)
            assert ball(seed, min(seed), n) == seed
            assert s <= set.union(*(ball(set(range(n)), u, 2*r) for u in seed))
            tested += 1
            multi += len(centers) > 1
    print("region and radius pairs", tested, "multiple centers", multi)


if __name__ == "__main__":
    masks()
    nets()
