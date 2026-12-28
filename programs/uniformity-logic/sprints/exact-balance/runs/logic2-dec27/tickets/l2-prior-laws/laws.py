"""Exact local-law controls. Standard library only. Run without -O."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def perturbation(m, k):
    """Mass on the number of active bits among k distinct blocks."""
    assert 3 <= k <= m
    base = [Q(comb(m, t)*comb(m, k-t), comb(2*m, k)) for t in range(k+1)]
    delta = min(base[:4])/8
    mass = [b + delta*(-1)**t*comb(3, t) for t, b in enumerate(base)]
    assert min(mass) > 0 and sum(mass) == 1

    def atom(d, a):
        """A particular d-bit pattern of weight a, including the empty one."""
        return sum(mass[t]*comb(k-d, t-a)/comb(k, t)
                   for t in range(a, a+k-d+1))
    return delta, atom


def counts(m, k):
    nblocks = 2*m
    delta, prob = perturbation(m, k)
    for d in range(k+1):
        for a in range(d+1):
            assert 0 < prob(d, a) <= 1
            if d < k:
                assert prob(d, a) == prob(d+1, a+1) + prob(d+1, a)
            if d <= 2:
                assert prob(d, a) == Q(comb(nblocks-d, m-a), comb(nblocks, m))
    # Y is the formal sum of the block bits. Calculate each moment directly.
    p, q, r = (prob(i, i) for i in [1, 2, 3])
    y = nblocks*p
    yy = y + nblocks*(nblocks-1)*q
    assert y == m and yy == m*m
    xy = p + (nblocks-1)*q
    xyy = xy + 2*(nblocks-1)*q + (nblocks-1)*(nblocks-2)*r
    xxz = 4*((2-m)*q + (nblocks-2)*r)
    xp = 64*(xyy-2*m*xy+m*m*p) - 8*(xy-m*p)
    change = -6*delta/(k*(k-1)*(k-2))
    assert xxz == 4*(nblocks-2)*change < 0
    assert xp == 64*(nblocks-1)*(nblocks-2)*change < 0
    return -xp/(1-p)


def graph(bits):
    """Return the ballot and named induced radius-two ball at every vertex."""
    n = 6 + 4*len(bits)
    nbr = {i: set() for i in range(1, n+1)}
    edges = [(i, i+1) for i in range(2, 6)]
    for j, active in enumerate(bits):
        v = 7+4*j
        edges += [(v, v+1), (v+2, v+3)]
        if not active:
            edges += [(v+1, v+2), (v+3, v)]
    for v, w in edges:
        assert v != w and w not in nbr[v]
        nbr[v].add(w)
        nbr[w].add(v)
    assert max(map(len, nbr.values())) <= 2
    assert [v for v in nbr if not nbr[v]] == [1]
    result = {}
    for v in nbr:
        nodes = {v}
        for _ in range(2):
            nodes = nodes.union(*(nbr[u] for u in nodes))
        induced = sorted((u, w) for u in nodes for w in nbr[u] & nodes if u < w)
        result[v] = (len(nbr[v]) <= 1, v, tuple(sorted(nodes)), tuple(induced))
    assert sum(v[0] for v in result.values()) == 3 + 4*sum(bits)
    return result


def named():
    """Exhaust every set of at most three names in a 30-vertex example."""
    m, k = 3, 3
    prob = perturbation(m, k)[1]
    graphs = {bits: graph(bits) for bits in product((0, 1), repeat=2*m)}
    balanced = [g for bits, g in graphs.items() if sum(bits) == m]
    tables = {}
    for j in range(k+1):
        for subset in combinations(range(1, 8*m+7), j):
            blocks = sorted({(v-7)//4 for v in subset if v >= 7})
            law = Counter()
            for values in product((0, 1), repeat=len(blocks)):
                bits = [0]*(2*m)
                for i, b in zip(blocks, values):
                    bits[i] = b
                law[tuple(graphs[tuple(bits)][v] for v in subset)] += prob(len(blocks), sum(values))
            real = Counter(tuple(g[v] for v in subset) for g in balanced)
            assert set(law) == set(real) and sum(law.values()) == 1
            if j <= 2:
                assert all(w == Q(real[out], len(balanced)) for out, w in law.items())
            for i in range(j):
                reduced = Counter()
                for out, w in law.items():
                    reduced[out[:i]+out[i+1:]] += w
                assert reduced == tables[subset[:i]+subset[i+1:]]
            tables[subset] = law

    def moment(names):
        names = tuple(sorted(set(names)))
        return sum(w for out, w in tables[names].items() if all(v[0] for v in out))

    def slack(given):
        vertices = range(1, 8*m+7)
        n = len(vertices)
        first = sum(moment(given+[v]) for v in vertices)
        second = sum(moment(given+[v, w]) for v in vertices for w in vertices)
        return n*(n+1)*moment(given) - (4*n+2)*first + 4*second

    assert slack([]) == 0 and -slack([7])/(1-moment([7])) == counts(m, k)
    print(len(tables), "named laws, conditional slack given block 1 inactive =", counts(m, k))


def top_order(k):
    """First two bits agree on their joint law yet disagree given all others."""
    bits = range(k+1)
    tables = {}
    for missing in bits:
        subset = tuple(i for i in bits if i != missing)
        law = Counter()
        for value in product((0, 1), repeat=k):
            if missing < 2:
                keep = sum(value) % 2 == 1-missing
            else:
                keep = value[0] == value[1]
            if keep:
                law[value] += Q(1, 2**(k-1))
        assert sum(law.values()) == 1
        for j in range(k):
            small = subset[:j]+subset[j+1:]
            reduced = Counter()
            for v, p in law.items():
                reduced[v[:j]+v[j+1:]] += p
            assert tables.setdefault(small, reduced) == reduced
        if missing < 2:
            assert law[(1-missing,) + (0,)*(k-1)] == Q(1, 2**(k-1))


def anonymous(k, N):
    # Uniform exactly half on k names, restricted to smaller queries.
    assert N > k and N % 2 == 1 and k % 2 == 0
    pair = sum(Q((1-2*a)*(1-2*b)*comb(k-2, k//2-a-b), comb(k, k//2))
               for a, b in product((0, 1), repeat=2) if 0 <= k//2-a-b <= k-2)
    assert N + N*(N-1)*pair == Q(N*(k-N), k-1) < 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError('Checks require assertions')
    for size in [3, 4, 7, 11, 20, 35]:
        for level in range(3, size+1):
            assert counts(size, level) > 0
    named()
    for level in range(3, 9):
        top_order(level)
    for level in range(2, 34, 2):
        anonymous(level, 2*level+1)
    print("Block counts, parity and negative split controls passed.")
