"""Finite checks of the query circuit, dual comparison, and graph controls."""

from fractions import Fraction as Q
from itertools import permutations, product


def query_checks():
    # All seven words form an antichain. Use bit masks for subsets of points.
    points = (3, 12, 5, 10, 9, 6, 17)
    raw = [sum(1 << j for j, x in enumerate(points) if x >> i & 1)
           for i in range(5)]
    win, lose, full = 15, 112, 127
    # Each trial isolates a different triple inside a four-point bin.
    trials = [(1 | (1 << j),) + tuple(1 << i for i in range(1, 4) if i != j)
              for j in range(1, 4)]
    runs = varying = nontrivial = 0
    for neighbors in product(range(16), repeat=3):
        # Smallest and largest allowed answers, both extendible to positive
        # circuits by ORing point minterms. They bound all other answers.
        upper = [win | sum((1 << (i + 4)) for i, s in enumerate(neighbors) if s & a)
                 for a in range(16)]
        for query in (list(range(16)), upper):
            row = []
            for a, answer in enumerate(query):
                f = answer
                for wire in raw:
                    f &= wire | query[a & ~wire]
                assert f & a == a
                for i, s in enumerate(neighbors):
                    if (s & a).bit_count() <= 1:
                        assert not f & (1 << (i + 4))
                row.append(f)

            def classify(bin_mask):
                # In a four-point bin use a fourth color if all four
                # are neighbors. Otherwise three colors in different
                # trials can isolate the different neighborhoods.
                nonlocal varying, nontrivial
                colors = trials
                if any((s & bin_mask).bit_count() == 4 for s in neighbors):
                    colors = [(1, 2, 4, 8)]
                result = full
                successful_trials = 0
                for partition in colors:
                    current = 0
                    for cell in partition:
                        current |= row[bin_mask & cell]
                    successful_trials += not (current & lose)
                    nontrivial += bool(current & lose)
                    result &= current
                varying += successful_trials == 0
                assert result & bin_mask == bin_mask and not result & lose
                return result

            bins = [classify(a) for a in range(16)]
            for a in range(16):
                assert bins[a] | bins[win ^ a] == win
                runs += 1
    assert varying and nontrivial
    print("graphs", 16**3, "assemblies", runs,
          "bins needing different trials", varying, "individual false hits", nontrivial)


def comparisons():
    gates = tails = 0
    for b in (Q(1), Q(3, 2), Q(9, 5), Q(7), Q(45, 4)):
        ell = 1 + 2*b
        for j in range(1, 33):
            cut = [max(bad for bad in range(j + 1)
                       if (2*ell - 1)*good > (2*ell + 1)*bad)
                   for good in range(1, j + 1)]
            for a in range(j + 1):
                for bad in range(j - a + 1):
                    # A is a count of ANDs and j-bad counts ORs on dual inputs.
                    circuit = any(a >= i and j-bad >= j-c
                                  for i, c in enumerate(cut, 1))
                    q, r = Q(a + bad, j), Q(a - bad, j)
                    assert circuit == (r - q/(2*ell) > 0)
                    gates += 1
                    if a == bad:
                        continue
                    if a < bad:
                        assert r - q/(2*ell) + q/(8*ell) <= r
                    elif q <= ell*r:
                        assert -(r - q/(2*ell)) + q/(8*ell) <= -3*r/8
                        assert circuit
                    elif q >= 4*ell*r:
                        assert r - q/(2*ell) + q/(8*ell) <= -r/2
                        assert not circuit
                    else:
                        continue
                    tails += 1
    print("comparison gates", gates, "sign estimates", tails)


def covers():
    # Directed loops are ignored. A compatible graph cannot contain
    # an arc from a minus to a plus. Test every directed four-vertex graph.
    edges = [(u, v) for u in range(4) for v in range(4) if u != v]
    for mask in range(1 << len(edges)):
        arcs = [e for i, e in enumerate(edges) if mask >> i & 1]
        touched = set()
        for u, v in arcs:
            if u not in touched and v not in touched:
                touched.update((u, v))
        assert all(u in touched or v in touched for u, v in arcs)
        compatible = sum(all(sign >> u & 1 or not sign >> v & 1 for u, v in arcs)
                         for sign in range(16))
        assert Q(compatible, 16) <= Q(3, 4)**(len(touched)//2)
    print("directed graphs", 1 << len(edges))


def matchings():
    # Four tags per sign. Split along the first differing rail.
    plus = (0, 3, 5, 6)
    minus = (1, 2, 4, 7)
    graphs = []
    realized = 0
    for perm in permutations(minus):
        groups = [[] for _ in range(6)]
        for u, v in zip(plus, perm):
            i = ((u ^ v) & -(u ^ v)).bit_length() - 1
            rail = 2*i + (u >> i & 1)
            assert (v >> i & 1) != rail % 2
            groups[rail].append((u, v))
        for group in groups:
            key = list(range(8))
            for u, v in group:
                key[v] = u
            for u, v in product(plus, minus):
                # One exact atom and both signs of the three key bits.
                answers = [(1, 0, 1)]
                for i, s in product(range(3), range(2)):
                    answers.append(((key[u] >> i & 1) ^ s, (key[v] >> i & 1) ^ s, 2))
                gap = sum(w*(x-y) for x, y, w in answers)
                reverse = sum(w*(1-x)*y for x, y, w in answers)
                assert gap == 1 and reverse == 2*(key[u] ^ key[v]).bit_count()
                assert (reverse <= gap) == ((u, v) in group)
                realized += 1
        graphs.append(tuple(1 << minus.index(v) for v in perm))

    histogram = {}
    for p, q, r in product(graphs, repeat=3):
        neighbors = [x | y | z for x, y, z in zip(p, q, r)]
        assert sum(s.bit_count() for s in neighbors) <= 3*4
        size = 0
        for a in range(16):
            forbidden = 0
            for i, adjacent in enumerate(neighbors):
                if a >> i & 1:
                    forbidden |= adjacent
            size = max(size, min(a.bit_count(), 4-forbidden.bit_count()))
        histogram[size] = histogram.get(size, 0) + 1
    print("matching triples by largest balanced hole", sorted(histogram.items()),
          "key comparisons", realized)


def cheap_list():
    # Six logical bits of tag, with I = 1. The signed character construction
    # is scaled so that the gap is one. Uniform noise makes all pairs eligible.
    n = 64
    sign = [1 if (19*i+7) % n < n//2 else -1 for i in range(n)]

    def chi(v, u):
        return 1 - 2*((v & u).bit_count() & 1)

    weights = [Q(sum(sign[u]*chi(v, u) for u in range(n)), n) for v in range(n)]
    left = 8 - sum(abs(w) for w in weights)
    assert left >= 0
    laws = [(abs(w), v, 1 if w >= 0 else -1) for v, w in enumerate(weights) if w]
    laws.extend((left/2, 0, s) for s in (-1, 1))
    laws.extend((Q(4, n), v, s) for v in range(n) for s in (-1, 1))
    total = sum(w for w, v, s in laws)
    assert total == 16
    # Each truth vector is a positive function on tag rails, by dual parity.
    vectors = [tuple((1+s*chi(v, u))//2 for w, v, s in laws) for u in range(n)]
    denom = 128
    paid = [int(denom*w) for w, v, s in laws]
    assert all(Q(i, denom) == w for i, (w, v, s) in zip(paid, laws))
    plus = [u for u in range(n) if sign[u] > 0]
    minus = [u for u in range(n) if sign[u] < 0]
    minimum = denom*total
    for u, v in product(plus, minus):
        gap = sum(w*(x-y) for w, x, y in zip(paid, vectors[u], vectors[v]))
        reverse = sum(w*(1-x)*y for w, x, y in zip(paid, vectors[u], vectors[v]))
        assert gap == denom and reverse >= 2*denom
        # A fresh tag minterm chosen for this winner alone defeats strictness.
        assert reverse <= gap + total*denom
        minimum = min(minimum, reverse)
    print("signed character pairs", len(plus)*len(minus), "minimum B", Q(minimum, denom))


if __name__ == "__main__":
    query_checks()
    comparisons()
    covers()
    matchings()
    cheap_list()
