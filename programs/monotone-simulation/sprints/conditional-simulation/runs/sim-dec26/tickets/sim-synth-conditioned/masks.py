"""Small exact checks for masks.md, using only the Python standard library."""
from fractions import Fraction
from itertools import combinations, product
from math import comb


def choose(s, k):
    return (frozenset(t) for t in combinations(s, k))


def masks():
    rows = 0
    for sizes in product(range(1, 4), repeat=2):
        b, c = sizes
        zeros = range(b + c + 4)
        for g in range(1, 4):
            holes = [frozenset((i, j)) | u for i, j, u in product(
                range(b), range(b, b+c), choose(range(b+c, b+c+4), g))]
            assert len(set(holes)) == b * c * comb(4, g)
            for hidden in range(3+g):
                for omitted in choose(zeros, hidden):
                    # An arbitrary threshold trace can omit at most 2+g.
                    hits = [x for x in holes if x <= omitted]
                    assert len(hits) == (omitted in holes)
                    rows += 1
            for z in range(b+1):
                for t in range(c+1):
                    for w in range(5):
                        requested = (set(range(z)) | set(range(b, b+t))
                                     | set(range(b+c, b+c+w)))
                        count = sum(not requested & x for x in holes)
                        assert count == (b-z)*(c-t)*comb(4-w, g)
                        rows += 1
    return rows


def density():
    rows = 0
    for v in range(128, 2049, 32):
        k = (v+1)//2
        r = comb(v, 2)
        D = r - comb(k, 2)
        L = r//2 - comb(k, 2)
        for t in (2, 3, 4, v//32):
            b = comb(k + t//2, 2) - comb(k, 2)
            M = D-b
            assert 4 * min(L-b, D-L-b) >= D
            # Probability a specified extra pattern is realized, tested
            # at both endpoints (minimum there by log concavity).
            for q in (L, L-b):
                # Check a conservative binomial tail via a rational
                # moment at 3/2 for sampling without replacement.
                assert q <= M
                tail = v*(2*M+q)**(v-1)*2**(k-1)
                scale = (2*M)**(v-1)*3**(k-1)
                if v >= 768:
                    assert 2*tail <= scale
                rows += 1
                if v <= 256:
                    assert comb(M, q) * 4**b >= comb(D, L)
    return rows


def levels():
    rows = 0
    for counts in product(range(6), repeat=4):
        total = sum(counts)
        if not total:
            continue
        law = [Fraction(c, total) for c in counts]
        buckets = [[i for i, p in enumerate(law)
                    if Fraction(1, 2**(j+1)) < p <= Fraction(1, 2**j)]
                   for j in range(3)]
        band = max(buckets, key=lambda s: sum(law[i] for i in s))
        mass = sum(law[i] for i in band)
        assert mass >= Fraction(1, 6)
        assert len(band) * max(law) >= mass
        for k in range(len(band)+1):
            for hits in choose(band, k):
                assert 2 * sum(law[i] for i in hits) >= mass*k/len(band)
                rows += 1
    return rows


def panels():
    # All old panel graphs, two outside vertices, all edge choices.
    rows = 0
    v, small = 7, 3
    k, need = 4, 2
    core = tuple(range(k-need+small))
    panel = tuple(range(k-need, len(core)))
    outside = tuple(range(len(core), v))
    ports = set(combinations(panel, 2))
    fixed = set(combinations(core, 2))-ports
    optional = set(combinations(range(v), 2))-fixed-ports
    tests = [set(combinations(t, 2)) for t in combinations(range(v), k)]
    for size in range(len(optional)+1):
        for fill in choose(optional, size):
            if any(sum(i in e for e in fill) >= k-1 for i in outside):
                continue
            for a in range(len(ports)+1):
                for y in choose(ports, a):
                    graph = fixed | fill | y
                    assert len(graph) == len(fixed)+size+a
                    assert any(t <= graph for t in tests) == bool(y)
                    rows += 1
    return rows


if __name__ == "__main__":
    print("mask rows", masks(), "margins", density(),
          "level rows", levels(), "panel rows", panels())
