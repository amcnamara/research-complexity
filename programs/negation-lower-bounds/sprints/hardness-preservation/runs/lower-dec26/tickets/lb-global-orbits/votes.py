"""An actual orbit distinction, composition checks and constant faults."""
from itertools import combinations, permutations, product


def example():
    vertices = range(5)
    edges = list(combinations(vertices, 2))
    triangles = [frozenset(combinations(s, 2)) for s in combinations(vertices, 3)]
    perms = list(permutations(vertices))

    def image(g, pi):
        return frozenset(tuple(sorted((pi[i], pi[j]))) for i, j in g)

    def label(g):
        return int(any(tri <= g for tri in triangles))

    words = [frozenset(s) for s in combinations(edges, 4)]
    rank, orbits = {}, []
    for g in words:
        if g in rank:
            continue
        orb = sorted({image(g, pi) for pi in perms}, key=lambda w: sorted(w))
        orbits.append((label(g), len(orb)))
        if label(g):
            assert len(orb) in (10, 60)
            ranks = [1]*10 if len(orb) == 10 else [0]*30+[2]*30
        else:
            half = len(orb)//2
            ranks = [1]*(len(orb)-half)+[2]*half
        rank.update(zip(orb, ranks, strict=True))
    print("orbits (answer, size)", sorted(orbits))
    rows = {0: [], 1: []}
    for g in words:
        f = label(g)
        scores = [2*rank[image(g, pi)]+f for pi in perms]
        votes = [sum(s >= 2*j+1 for s in scores) for j in range(4)]
        assert (votes[1]+votes[2] >= 90) == f
        rows[f].append(votes + [sum(scores), votes[1]+votes[2]])
    gaps = [min(x[i] for x in rows[1])-max(x[i] for x in rows[0])
            for i in range(6)]
    print("gaps in permutation totals", gaps)
    assert gaps == [0, 0, 0, 0, 0, 60]

    def score(g):
        r = rank[g] if len(g) == 4 else (0 if len(g) < 4 else 3)
        return 2*r+label(g)

    covers = 0
    for d in range(11):
        for s in combinations(edges, d):
            g = frozenset(s)
            for e in set(edges)-g:
                assert score(g) <= score(g | {e})
                covers += 1
    print("positive score covers", covers)


def faults():
    def decode(q, r, f, fault, value):
        active = [True]
        for level in range(q):
            half = 1 << (q-level-1)
            bit = any(a and r >= (2*i+1)*half for i, a in enumerate(active))
            neg = value if level == fault else not bit
            active = [a and b for a in active for b in (neg, bit)]
        return any(a and 2*r+f >= 2*i+1 for i, a in enumerate(active))

    tests = 0
    for q in range(1, 14):
        mid = 2**(q-1)
        rows = [(mid-1, 0), (mid-1, 1), (mid, 0), (mid, 1)]
        for r, f in rows:
            assert decode(q, r, f, -1, 0) == f
        for pos in range(q):
            for stuck in (0, 1):
                assert any(decode(q, r, f, pos, stuck) != f for r, f in rows)
                tests += 1
    print("constant substitutions detected", tests)


def high_support():
    count = 0
    for k in (1, 2, 4, 8):
        for n in range(1, k+1):
            for supp in combinations(range(k), n):
                l = k if n == k else 2*k-1-n
                assert k <= l <= 2*k-1
                high = [k+x for x in supp] if n == k else [l+1+i for i in range(n)]
                assert set(range(l+1)) | set(high) == set(range(2*k))
                if n < k:
                    for i, x in enumerate(supp):
                        for f in (0, 1):
                            for d in range(4*k):
                                if d <= 2*l+1:
                                    test = True
                                else:
                                    a, e = divmod(d-2*(l+1), 2)
                                    test = 2*x+f >= 2*supp[a]+e
                                assert test == (2*high[i]+f >= d)
                count += 1
    print("high-side supports", count)


def composition():
    rows = 0
    for k in (1, 2, 4):
        for j in range(1, 7):
            for ranks in product(range(k), repeat=j):
                for f in (0, 1):
                    scores = [2*r+f for r in ranks]
                    for a in range(k):
                        odd = sum(s >= 2*a+1 for s in scores)
                        even = sum(s >= 2*a for s in scores)
                        for i, r in enumerate(sorted(ranks, reverse=True), 1):
                            assert (odd >= i) == (2*r+f >= 2*a+1)
                            assert (even >= i) == (r >= a)
                    u = sum(s >= 2*a for s in scores for a in range(1, k))
                    z = sum(scores[0] >= 2*a+1 for a in range(k))
                    z += sum(s >= 2*a for s in scores[1:] for a in range(1, k))
                    assert (u, z) == (sum(ranks), sum(ranks)+f)
                    rows += 1
    print("statistic and sum rows", rows)


if __name__ == '__main__':
    example()
    composition()
    faults()
    high_support()
