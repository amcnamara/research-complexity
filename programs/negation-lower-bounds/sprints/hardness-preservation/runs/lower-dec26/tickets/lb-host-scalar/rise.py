"""Exact small controls for the subset selection, mask split and repeated odd cuts."""
from collections import Counter


def subsets(x):
    y = x
    while y:
        yield y
        y = (y-1) & x
    yield 0


def monotone(m, levels):
    table = [0]*(1 << m)

    def generate(i):
        if i == len(table):
            yield tuple(table)
            return
        low = max((table[i ^ (1 << j)] for j in range(m) if i & (1 << j)), default=0)
        for table[i] in range(low, levels):
            yield from generate(i+1)

    yield from generate(0)


def weights(m, a, b):
    # Numerator for a product sample at density a/(a+b).
    return [a**x.bit_count() * b**(m-x.bit_count()) for x in range(1 << m)]


def compress(m):
    count = Counter()
    cube = range(1 << m)
    for f in monotone(m, 2):
        count["functions"] += 1
        mins = [x for x in cube if f[x] and all(not f[t] for t in subsets(x) if t != x)]
        for d in (1, 2):
            if any(x.bit_count() > 2*d for x in mins):
                continue
            for a, b in [(1, 3), (1, 1), (2, 1)]:
                p = weights(m, a, b)
                n = sum(p)
                u = weights(m, a*a+2*a*b, b*b)
                assert sum(u) == n*n
                for den in (2, 4, 8):
                    # The small test uses eta=1/den and the exact strict cut.
                    cores = [x for x in cube if x.bit_count() <= d and
                             den*sum(p[z] for z in cube if not f[x | z]) < n]
                    approx = [any(x & t == t for t in cores) for x in cube]
                    gains = [z for z in cube if approx[z] and not f[z]]
                    joint = 0
                    for z in gains:
                        retained = sum(p[x]*p[(z ^ x) | y]
                                       for x in subsets(z) if approx[x] for y in subsets(x))
                        assert u[z] <= (2**d)*retained
                        joint += retained
                    assert den*joint <= n*n
                    count["tests"] += 1
                    count["gains"] += len(gains)
                    terms = [next(t for t in mins if t & x == t)
                             for x in cube if f[x] and not approx[x]]
                    if not terms:
                        continue
                    count["losses"] += len(terms)
                    mass = [sum(s & t == s for t in terms) for s in cube]
                    for r in (1, 2, 5):
                        score = [r**s.bit_count()*mass[s] for s in cube]
                        for x in cube:
                            if score[x] < max(score):
                                continue
                            count["cores"] += 1
                            for y in subsets((1 << m)-1-x):
                                assert mass[x | y] * r**y.bit_count() <= mass[x]
                            # If uncovered, this particular core either exceeds
                            # d or the residual terms miss with probability >= eta.
                            if x.bit_count() <= d:
                                assert den*sum(p[z] for z in cube if not f[x | z]) >= n
    return dict(count)


def repeated(m):
    # Every rank on a small cube. The seed surrogate has two disjoint
    # minimal images {0,1} and {2,3}.
    cube = range(1 << m)
    h = [int(x & 3 == 3 or x & 12 == 12) for x in cube]
    a, b = 23, 121
    w = weights(m, a, b)
    steps = 3
    table = [weights(m, (a+b)**t - b**t, b**t) for t in range(steps+1)]
    n = sum(w)
    count = Counter()
    for rank in monotone(m, 3):
        count["ranks"] += 1
        success = []
        for x in cube:
            i = rank[x]
            cut = [int(2*rank[x | z]+h[x | z] >= 2*i+1) for z in cube]
            assert all(g >= yes for g, yes in zip(cut, h))
            gains = [g and not h[x | z] for z, g in enumerate(cut)]
            assert all(int(up) <= rank[x | z]-i for z, up in enumerate(gains))
            success.append(sum(w[z] for z in cube if gains[z]))
        numerator = 0
        for t in range(steps):
            new = sum(table[t][x] * success[x] for x in cube)
            difference = sum((table[t+1][x]-n*table[t][x])*rank[x] for x in cube)
            assert new <= difference
            numerator = n*numerator + new
            count["rounds"] += 1
        assert numerator <= n**steps * (rank[-1]-rank[0])
        count["cuts"] += len(cube)
    return dict(count)


if __name__ == "__main__":
    print("mask", compress(4))
    print("rank", repeated(4))
