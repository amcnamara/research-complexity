"""Finite controls for the hour-six graph observation bound. Standard Python."""
from collections import Counter
from itertools import combinations
from math import comb, factorial, prod


def graph(n, mask):
    """An edge set on [0,n), with the selected vertices as true starts."""
    selected = [i for i in range(n) if mask >> i & 1]
    if len(selected) == 1:
        return frozenset(e for e in combinations(range(n), 2) if selected[0] in e)
    return frozenset(combinations(selected, 2))


def answers(n, edges):
    """If there is an isolate, require a neighbor. Otherwise require universality."""
    degree = [sum(i in edge for edge in edges) for i in range(n)]
    threshold = 1 if 0 in degree else n - 1
    return sum(1 << i for i, d in enumerate(degree) if d >= threshold)


def interpolation(n, a):
    # At nodes i(n-i), the polynomial takes value 1 iff i >= a.
    # Check by exact integer sums after clearing the common denominator.
    h = n // 2
    nodes = [i*(n-i) for i in range(h+1)]
    den = prod(y-x for x, y in combinations(nodes, 2))
    coeff = [0]*(h+1)
    for x in nodes[a:]:
        poly, divisor = [1], 1
        for y in nodes:
            if y == x:
                continue
            poly = [u-y*v for u, v in zip([0]+poly, poly+[0])]
            divisor *= x-y
        assert den % divisor == 0
        coeff = [u+v*(den//divisor) for u, v in zip(coeff, poly)]
    assert coeff[-1] != 0
    for b in range(n+1):
        x = b*(n-b)
        assert sum(c*x**j for j, c in enumerate(coeff)) == den*(a <= b <= n-a)
    return coeff, den


def run():
    graphs = deletions = thresholds = 0
    for n in range(3, 13):
        k = 2*(n//2)
        groups = [[], []]
        distinct = set()
        for subset in range(1 << k):
            edges = graph(n, subset)
            assert edges not in distinct
            distinct.add(edges)
            observed = answers(n, edges)
            assert observed == subset
            groups[subset.bit_count() % 2].append(observed)
        graphs += len(distinct)
        # Each list contains responses on all vertices. Drop any free coordinate.
        # All smaller marginals, including repeats, follow by projection.
        for i in range(k):
            even, odd = (Counter(row & ~(1 << i) for row in group)
                         for group in groups)
            assert even == odd and len(even) == 1 << (k-1)
            deletions += 1
        for a in range(1, n//2+1):
            coeff, den = interpolation(n, a)
            counts = []
            for group in groups:
                hist = Counter(m.bit_count() for m in group)
                count = sum(v for b, v in hist.items() if a <= b <= n-a)
                counts.append(count)
                moments = [sum(v*(b*(n-b))**j for b, v in hist.items())
                           for j in range(len(coeff))]
                assert sum(c*m for c, m in zip(coeff, moments)) == count*den
            gap = sum((-1)**b * comb(k, b) for b in range(a, n-a+1))
            predicted = 2*comb(n-1, a-1) if k == n else (
                comb(n-2, a-1) - (comb(n-2, a-2) if a > 1 else 0))
            assert counts[0]-counts[1] == gap == (-1)**a * predicted != 0
            thresholds += 1
    print(graphs, "distinct graphs,", deletions, "coordinate deletions,",
          thresholds, "central bands")

    # A separate full-universe test. No promise on the graph or its degrees.
    total = 0
    for n in range(3, 7):
        edges = list(combinations(range(n), 2))
        hist = Counter()
        for mask in range(1 << len(edges)):
            g = {e for i, e in enumerate(edges) if mask >> i & 1}
            hist[answers(n, g).bit_count()] += 1
        total += sum(hist.values())
        for a in range(1, n//2+1):
            c, den = interpolation(n, a)
            pairs = [sum(v*(b*(n-b)*factorial(n-1)**2)**j
                         for b, v in hist.items()) for j in range(len(c))]
            recovered = sum(w*(t//factorial(n-1)**(2*j))
                            for j, (w, t) in enumerate(zip(c, pairs)))
            assert recovered == den*sum(v for b, v in hist.items() if a <= b <= n-a)
    print(total, "labelled graphs in full-universe controls")


if __name__ == "__main__":
    run()
