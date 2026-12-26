"""Exact finite tests of blocks.md, parallel.md and matched.md. Standard Python 3.10+."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import prod


def bit(mask, v):
    return (mask >> v) & 1


def odd(mark, component):
    return (mark & component).bit_count() % 2


def bond_atoms(n, edges, upper=False):
    """Direct FK weights 2^clusters prod(open: 2a, closed: b-a), t=a/b.

    Omit the cluster factor for independent opening with p=2t/(1+t).
    """
    mass = Counter()
    for mask in range(1 << len(edges)):
        parts = [1 << i for i in range(n)]
        w = 1
        for e, (i, j, t) in enumerate(edges):
            if bit(mask, e):
                w *= 2 * t.numerator
                if parts[i] != parts[j]:
                    union = parts[i] | parts[j]
                    for v in range(n):
                        if bit(union, v):
                            parts[v] = union
            else:
                w *= t.denominator - t.numerator
        if w:
            mass[tuple(parts)] += w if upper else w * (1 << len(set(parts)))
    return mass


def spin_atoms(n, edges):
    """Independent check by summing visible spin weights prod(1+t x_i x_j)."""
    return [prod(t.denominator + (1 - 2 * (bit(x, i) ^ bit(x, j))) * t.numerator
                 for i, j, t in edges) for x in range(1 << n)]


def distances(n, mass, spins):
    z = sum(mass.values())
    assert z == sum(spins)
    d = {}
    for i, j in combinations(range(n), 2):
        separated = sum(w for a, w in mass.items() if a[i] != a[j])
        disagree = sum(w for x, w in enumerate(spins) if bit(x, i) != bit(x, j))
        assert separated == 2 * disagree
        d[i, j] = d[j, i] = Q(separated, z)
    return d


def join_and_signs(n, d, spins):
    """Pair marks or use singletons. The triangle inequality shortcuts unmarked sites."""
    @lru_cache(None)
    def join(mark):
        if not mark:
            return Q(0), ()
        i = (mark & -mark).bit_length() - 1
        rest = mark ^ (1 << i)
        w, pairs = join(rest)
        best = (1 + w, ((i, -1),) + pairs)
        for j in range(i + 1, n):
            if bit(rest, j):
                w, pairs = join(rest ^ (1 << j))
                best = min(best, (2 * d[i, j] + w, ((i, j),) + pairs))
        return best

    def check(mark, r):
        price, pairs = join(mark)
        # Choose each sign once by the inner product with the partial sum.
        def corr(i, j):
            return 1 if i == j else 1 - d[i, j]

        a = [0] * n
        for i, j in pairs:
            cross = sum(c * (corr(i, h) - (0 if j < 0 else corr(j, h)))
                        for h, c in enumerate(a))
            sign = -1 if cross > 0 else 1
            a[i] += sign
            if j >= 0:
                a[j] -= sign
        moment = 0
        for x, w in enumerate(spins):
            y = sum(c * (1 - 2 * bit(x, v)) for v, c in enumerate(a))
            assert (sum(a) - y) % 4 == 2 * odd(mark, x)
            moment += w * y**2
        assert r <= Q(moment, sum(spins)) <= price
        return price

    return check


# Two-terminal tables. Key = connected, left parity, right parity (zero
# when connected). Payload = unnormalized mass and first two raw moments
# of the count of odd components disjoint from the terminals.
def put(table, key, moments, charge=0, factor=1):
    p, a, b = moments
    row = table[key]
    row[0] += factor * p
    row[1] += factor * (a + charge * p)
    row[2] += factor * (b + 2 * charge * a + charge**2 * p)


def edge(t):
    return {(0, 0, 0): (t.denominator - t.numerator, 0, 0),
            (1, 0, 0): (t.numerator, 0, 0)}


def combine(left, right, shared=None):
    result = defaultdict(lambda: [0, 0, 0])
    for (d, l, r), (p, a, b) in left.items():
        for (e, u, v), (q, c, h) in right.items():
            moments = p*q, q*a+p*c, q*b+2*a*c+p*h
            if shared is None:  # parallel, exactly one new cycle iff both intact
                key = (1, l ^ r ^ u ^ v, 0) if d or e else (0, l ^ u, r ^ v)
                put(result, key, moments, factor=1 + d*e)
            else:  # series
                middle = r ^ u ^ shared
                if d and e:
                    put(result, (1, l ^ middle, 0), moments)
                elif d:
                    put(result, (0, l ^ middle, v), moments)
                elif e:
                    put(result, (0, l, middle), moments)
                else:
                    put(result, (0, l, v), moments, charge=middle)
    return result


def ring_table(groups, mark):
    """Close a chain to a ring, charging the rank tilt once more if intact."""
    chain = None
    for i, paths in enumerate(groups):
        bundle = None
        for path in paths:
            table = edge(path[0][2])
            for u, _, t in path[1:]:
                table = combine(table, edge(t), bit(mark, u))
            bundle = table if bundle is None else combine(bundle, table)
        chain = bundle if chain is None else combine(chain, bundle, bit(mark, i))
    answer = defaultdict(lambda: [0, 0, 0])
    for (d, l, r), row in chain.items():
        put(answer, 0, row, charge=l ^ r ^ bit(mark, 0), factor=1+d)
    return tuple(answer[0])


def as_ring(spec):
    n = len(spec)
    groups, edges = [], []
    for i, links in enumerate(spec):
        group = []
        for params in links:
            vertices = [i] + list(range(n, n + len(params) - 1)) + [(i+1) % len(spec)]
            n += len(params) - 1
            path = list(zip(vertices, vertices[1:], params))
            group.append(path)
            edges.extend(path)
        groups.append(group)
    return n, edges, groups


def short_path_test(groups, d, mark, mass):
    """Equations (12) and (13). Orient each contracted ring clockwise."""
    z = sum(mass.values())
    total = 0
    for paths in groups:
        a, b = paths[0][0][0], paths[0][-1][1]
        head = Q(sum(w for x, w in mass.items()
                     if x[a] != x[b] and odd(mark, x[b])), z)
        total += head
        for i, path in enumerate(sorted(paths, key=lambda p: sum(1-t for _, _, t in p))):
            s = sum(1-t for _, _, t in path)
            if s >= Q(1, 2):
                continue
            tau = prod(t for _, _, t in path)
            outside = d[a, b] / (1 - tau)
            # When separated outside, path law is product. Otherwise the
            # two hubs cannot be separated after adding the path.
            assert 0 <= outside <= 1
            inner = [u for u, _, _ in path[1:]]
            eu = Q(sum(w * sum(odd(mark, c) for c in {x[u] for u in inner}
                               if c != x[a] and c != x[b]) for x, w in mass.items()), z)
            par = 0
            costs, failures = [Q(0), Q(0)], [Q(0), Q(0)]
            for u, v, t in path:
                failures[par] += 1-t
                costs[par] += 2*d[u, v]
                par ^= bit(mark, v)
            small = min(failures)
            cost = costs[failures.index(small)]
            assert cost <= 2*small*(s+outside)
            assert eu >= failures[0]*failures[1]/4
            if i == 0:
                assert head >= small*outside/2
                assert cost <= 16*eu + 4*head
            else:
                assert outside <= s and cost <= 32*eu
    return total


def test_ring(name, spec, marks=None):
    n, edges, groups = as_ring(spec)
    mass = bond_atoms(n, edges)
    spins = spin_atoms(n, edges)
    d = distances(n, mass, spins)
    check = join_and_signs(n, d, spins)
    z = sum(spins)
    if marks is None:
        marks = range(1 << n)
    largest = [Q(0), Q(0)]
    for mark in marks:
        assert mark < 1 << n
        hist = Counter()
        for x, w in mass.items():
            hist[sum(odd(mark, c) for c in set(x))] += w
        m1 = sum(k*w for k, w in hist.items())
        m2 = sum(k*k*w for k, w in hist.items())
        assert sum(w * (1 - 2*odd(mark, x)) for x, w in enumerate(spins)) == hist[0]
        assert (z, m1, m2) == tuple((1 << n)*a for a in ring_table(groups, mark))
        r = Q(m1, z)
        var = Q(m2, z) - r*r
        price = check(mark, r)
        assert short_path_test(groups, d, mark, mass) <= r
        if r:
            largest = [max(largest[0], var/r), max(largest[1], price/r)]
    print(name, "sites", n, "bonds", len(edges), "markings", len(marks),
          "max Var/R, W/R", *(str(v) for v in largest))


def dependent_counts():
    # Root 0, articulation 2, sole other mark 4. The two nonparent
    # finished counts are mutually exclusive but both have positive means.
    t = Q(1, 2)
    edges = [(i, j, t) for i, j in [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 2)]]
    mass = bond_atoms(5, edges)
    z = sum(mass.values())
    d = distances(5, mass, spin_atoms(5, edges))
    assert 1 - d[0, 2] == Q(2, 3) != t + (1-t)*t*t
    law = Counter()
    for x, w in mass.items():
        child = int(x[4] != x[2])
        parent = int(x[4] == x[2] and x[2] != x[0])
        law[child, parent] += Q(w, z)
        assert 2*(child+parent) == sum(odd(17, c) for c in set(x))
    assert law == {(0, 0): Q(4, 9), (0, 1): Q(2, 9), (1, 0): Q(1, 3)}
    assert 2*d[0, 4] == Q(10, 9)
    print("two triangles: covariance", -law[1, 0]*law[0, 1], "R", 2*d[0, 4])


def matched():
    """Work with integer powers. Each path reduces to one edge on hub-only marks."""
    for m in (3, 4, 6, 8, 10, 12, 16):
        n = 2*((3**m + 2**(m+1) - 1)//2**(m+1))
        f = Q(3, 4)**m
        v = Q(1, m*m)
        results = []
        for tau in [[Q(1, 4)]*m, [1-f/(1-v)**(m-1)] + [v]*(m-1)]:
            assert prod(1-t for t in tau) == f
            w = 2*f/(f + prod(1+t for t in tau))
            p = (1-w)**n
            r = n*w/(2-w)*(1-p)/(1+p)
            # Compute bundle by parallel composition, concatenate identical
            # bundles by binary powering with a mark at every join.
            bundle = edge(tau[0])
            for t in tau[1:]:
                bundle = combine(bundle, edge(t))
            chain = None
            power = n
            while power:
                if power & 1:
                    chain = bundle if chain is None else combine(chain, bundle, 1)
                power >>= 1
                if power:
                    bundle = combine(bundle, bundle, 1)
            answer = defaultdict(lambda: [0, 0, 0])
            for (d, l, h), row in chain.items():
                put(answer, 0, row, charge=1 ^ l ^ h, factor=1+d)
            z, a, b = answer[0]
            assert Q(a, z) == r
            assert Q(b, z) - r*r <= 16*r
            results.append(r)
        assert results[0] < results[1]
        print("m", m, "N", n, "R", *(f"{float(x):.8g}" for x in results))


if __name__ == "__main__":
    high, mid, low = Q(19, 20), Q(1, 2), Q(1, 7)
    test_ring("triangle", [[[mid]]] * 3)
    test_ring("heterogeneous", [
        [[high, high], [Q(9, 10), high, high]],
        [[Q(0), mid], [low]],
        [[high, Q(7, 8)]],
    ])
    test_ring("double routes", [[[high, high], [Q(9, 10), high]]] * 3,
              [0, 1, 3, 7, 8, 24, 63, 78, 85, 170, 255, 341, 448, 510, 511])
    test_ring("mixed routes", [[[low, mid], [mid, high]]] * 3,
              [0, 1, 3, 7, 8, 24, 63, 78, 85, 170, 255, 341, 448, 510, 511])
    dependent_counts()
    matched()
