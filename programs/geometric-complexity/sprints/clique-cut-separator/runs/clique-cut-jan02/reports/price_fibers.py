"""Exact controls for separate measurements, one winner and the pattern count."""
from itertools import combinations, product
from math import comb, prod


def partitions(n):
    if n == 0:
        yield ()
    else:
        for p in partitions(n-1):
            yield p+(1,)
            for i in range(len(p)):
                yield p[:i]+(p[i]+1,)+p[i+1:]


def rectangles():
    checks = 0
    for n in range(3, 10):
        peak = 0
        for p in partitions(n):
            area = sum(comb(v, 3) for v in p)*2**len(p)
            assert 8*area <= 5*2**n
            peak = max(peak, area)
            checks += 1
        if n >= 6:
            assert 8*peak == 5*2**n
    print("partitions", checks)


def run(u):
    labels = range(2*u)
    pairs = list(combinations(labels, 2))
    tight = [e for e in combinations(labels, 3) if len({i//2 for i in e}) < 3]
    assert len(tight) == u*(2*u-2)
    masks = {e: tuple(int(i in e and j in e) for i, j in pairs)
             for e in combinations(labels, 3)}
    base = [sum(masks[e][j] for e in tight) for j in range(len(pairs))]
    witnesses = {(j, v): next(e for e in tight if masks[e][j] == v)
                 for j in range(len(pairs)) for v in (0, 1)}
    # Equal unit weights on tight triples, plus one more unit on a test triple.
    mass = len(tight)+1
    def signed_tests(q):
        # Identically zero and two nonconstant polynomial signs.
        return (sum(q)-3*mass, prod(q), sum((2*r-1)**2 for r in q))
    def readings(e):
        q = [b+a for b, a in zip(base, masks[e])]
        assert signed_tests(q)[0] == 0 and min(signed_tests(q)[1:]) > 0
        # Compare a zero score and mass minus the opposite pairs.
        return q, mass-sum(a for (i, j), a in zip(pairs, q) if i//2 == j//2)
    hits = 0
    matches = 0
    for a,b,c in combinations(range(u), 3):
        tests = [(2*a, 2*b+i, 2*c+j) for i,j in product((0,1), repeat=2)]
        for e in tests:
            y, gap = readings(e)
            assert gap == 1
            assert all(masks[e] != masks[h] for h in tight)
            for j, value in enumerate(masks[e]):
                w, tie = readings(witnesses[j, value])
                assert tie == 0 and w[j] == y[j] and w != y
                matches += 1
        for word in product((0,1), repeat=u):
            color = [word[i//2] ^ (i%2) for i in labels]
            def mono(e):
                return len({color[i] for i in e}) == 1
            assert not any(map(mono,tight)) and sum(map(mono,tests)) == 1
            hits += 1
    print("axes, rows, matches, pattern tests",u,4*comb(u,3),matches,hits)


if __name__ == "__main__":
    rectangles()
    for size in range(3, 7):
        run(size)
