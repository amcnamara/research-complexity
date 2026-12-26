"""Check the forest proof's counts and padding. No HC oracle is used."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, prod


def subsets(s, k):
    return map(frozenset, combinations(sorted(s), k))


@cache
def group(b, q, x):
    """Count every preimage by its concrete live location, including empty fibers."""
    block = frozenset(range(b))
    h = b // 2
    hist = defaultdict(Counter)
    for u in q:
        for fixed in subsets(block - {u}, h):
            high = fixed | ({u} if x else set())
            assert (len(high) > h) == x
            hist[high][u] += 1
    den = len(q) * comb(b - 1, h)
    assert sum(map(sum_counts, hist.values())) == den
    result = []
    for high in subsets(block, h+x):
        match = high if x else block-high
        live = match & q
        assert hist[high] == Counter(live)
        expected = F(len(match)*len(q), b)
        assert F(len(live)*comb(b, h+x), den) == len(live)/expected
        # A request can hit a live location only on the zero side.
        counts = [sum(n for u, n in hist[high].items() if u not in label)
                  for label in subsets(q-high, 1)]
        if counts:
            assert min(counts) == len(live) - (1-x)
        result.append((len(live), expected, den, len(live) > 0 and not x))
    return result


def sum_counts(c):
    return sum(c.values())


@cache
def spare(k, u, t):
    # Symmetric reserve, t requests at the first t positions.
    ways = sum(min(s) >= t for s in subsets(range(k), u))
    assert ways == comb(k-t, u)
    assert k*ways >= (k-t*u)*comb(k, u)
    return ways


def exposure():
    # Overlapping supports on three data blocks. Each index misses one edge
    # in its own block. Reserve sizes and therefore denominators also differ.
    sizes = (4, 5, 6)
    groups = [frozenset(range(b)) for b in sizes]
    menu = [(tuple(q-{0} if j == i else q for i, q in enumerate(groups)), 18+j)
            for j in range(3)]
    cases = Counter()
    for x in product((0, 1), repeat=3):
        tables = [[group(b, q, bit) for b, q, bit in zip(sizes, entry, x)]
                  for entry, _ in menu]
        # The graph, including its fixed exterior, is the same for every
        # answer at the same tuple of reference ranks.
        shape = [range(len(tab)) for tab in tables[0]]
        ref = prod(map(len, shape))
        u = sum(x)+2
        lower = F(0)
        winners = set()
        for ranks in product(*shape):
            candidates = []
            good = True
            for j, ((_, k), tab) in enumerate(zip(menu, tables)):
                row = [dist[i] for dist, i in zip(tab, ranks)]
                good &= all(6*y >= 5*z for y, z, _, _ in row)
                den = comb(k, u) * prod(d for _, _, d, _ in row)
                # Give the adversary a request inside the selected set.
                # All genuine negative labels outside that set are free.
                for hit in [-1] + [i for i, entry in enumerate(row) if entry[3]]:
                    ways = spare(k, u, int(hit == -1))
                    ways *= prod(y-int(i == hit) for i, (y, _, _, _) in enumerate(row))
                    mass = F(ways, den)
                    raw = prod(y for y, _, _, _ in row)*comb(k, u)
                    conflict = F(u, k) if hit == -1 else F(1, row[hit][0])
                    assert mass == (1-conflict)*F(raw, den)
                    risk = F(u, k) if hit == -1 else 1/row[hit][1]
                    candidates.append((mass, j, hit, risk))
                    cases['one-request counts'] += 1
            if good:
                cases['good'] += 1
                for mass, _, _, risk in candidates:
                    if risk <= F(1, 4):
                        assert 4*mass*ref >= 1
                        cases['fiber bound'] += 1
            # The answer and the proof are allowed to change *after* seeing
            # all three groups. Count only their contribution to the union.
            mass, j, hit, _ = min(candidates)
            cases['reserve worst' if hit == -1 else 'data worst'] += 1
            winners.add(j)
            lower += mass / len(menu)
            cases['graphs'] += 1
        assert len(winners) > 1
        assert lower >= F(1, 8*len(menu))
        print(x, 'worst contribution', lower, 'using', len(winners), 'indices')
    # Control with one eligible position per answer in the first block.
    # Some choice of winner has zero likelihood on every reference graph.
    for x in (0, 1):
        tables = [group(4, frozenset({u}), x) for u in range(4)]
        for y in zip(*tables):
            assert min(a[0] for a in y) == 0 < max(a[0] for a in y)
            cases['unreachable controls'] += 1
    assert all(cases[name] for name in ('fiber bound', 'reserve worst', 'data worst'))
    print(dict(cases))


def ceil_log(n):
    return (n-1).bit_length()


def gap(n):
    from math import isqrt
    return 1 + isqrt(ceil_log(n)-1)


def placement():
    """Extreme prescribed labels, both parities, exact integer margins.

    beta = gamma = 1/32. Count the available locations symbolically.
    Upper bounds on record parts and excess vertices are used together,
    without building the huge graphs.
    """
    cases = Counter()
    for v in range(16, 20):
        r = comb(v, 2)
        V = r**128
        N, K = comb(V, 2), (V+1)//2
        g, d = gap(N), 1+gap(r)
        assert d-1 <= g <= r and (g-1)**2 < ceil_log(N) <= g*g
        ell = ceil_log(V)
        for star in (False, True):
            # Index the forest by consecutive leaves. The two sets are the
            # first and last three quarters. Take consecutive disjoint blocks
            # entirely from their intersection.
            m = V-1 if star else V//2
            edge_set = m-m//4
            assert edge_set**32 >= N
            div = (r+1)*ell**2
            block = (m+div-1)//div
            B = block*(r+1)
            assert block*(2*div) >= edge_set and block >= r+g
            assert B*ell**2 <= 2*V and B <= m - 2*(m//4)
            # The edge with index i uses (V-1,i) in the spanning star
            # and (2i,2i+1) in the matching. No vertex is used twice
            # except for the single star center.
            centers = 1 if star else B
            assert centers+B <= V
            gates = 12*(B*ell + v*ceil_log(v+1) + r + 1)
            parts = centers + B + v + gates + 1
            extra = B + v + 3*gates
            assert parts+2 <= K and K+extra <= V
            fixed_upper = comb(K+extra, 2)-B
            reach_lower = comb(K-parts, 2)+(V-K-extra)*(K-2)
            offset = r*(block//2)
            for w in ((N+2)//3, 2*N//3):
                assert w+g <= N
                for a in range(r+1):
                    outside = w-offset-a
                    assert 0 <= offset+a <= B-block
                    assert fixed_upper <= outside <= reach_lower
                    for t in range(min(a+g, r)+1):
                        fill = a+g-t
                        assert 0 <= fill <= a+g <= block
                        assert outside+offset+t+fill == w+g
                        cases['padding'] += 1
            cases['layouts'] += 1
        for start in range(r+1):
            for length in range(1, min(r-start+1, d)+1):
                weights = range(start, start+length)
                for t in weights:
                    # Some copy is complete at t. Every copy is sound at t.
                    assert any(a == t for a in weights)
                    assert all(t <= a+g for a in weights)
                    cases['band weights'] += 1
                for L, s in ((1, 0), (2, 7), (N, N**2)):
                    copies = length*8*L*(r+1)
                    assert copies*s+copies-1 < 8*d*L*(r+1)*(s+1)
                cases['bands'] += 1
    print(dict(cases))


if __name__ == '__main__':
    exposure()
    placement()
