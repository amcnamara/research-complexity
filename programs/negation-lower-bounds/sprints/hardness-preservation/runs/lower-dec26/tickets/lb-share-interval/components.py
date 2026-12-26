"""Independent finite checks of the component counts behind (41)."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import factorial


def assemblies(vertices):
    """Generate the labeled edges of each assembly with no component ordering."""
    if not vertices:
        yield ()
        return
    v = vertices[0]
    for u in vertices[1:]:
        for rest in assemblies(tuple(z for z in vertices if z not in (v, u))):
            yield ((v, u),) + rest
    for path in permutations(vertices, 4):
        if v not in path or path[0] > path[-1]:
            continue
        steps = tuple(tuple(sorted(pair)) for pair in zip(path, path[1:]))
        for rest in assemblies(tuple(z for z in vertices if z not in path)):
            yield steps + rest


def check(n):
    totals = Counter()
    seen = set()
    for edges in assemblies(tuple(range(n))):
        word = sum(1 << (i*n+j) for i, j in edges)
        assert word not in seen
        seen.add(word)
        totals[len(edges)] += 1
    assert len(totals) == 1 + n//4
    ratios = 0
    for k in range(1 + n//4):
        m = n//2 - 2*k
        edges = m + 3*k
        assert 2*m + 4*k == n
        assert m + 2*k == n//2
        assert totals[edges] * 2**(m+k)*factorial(m)*factorial(k) == factorial(n)
        if k >= 1 and m >= 2:
            observed = Fraction(totals[edges-1]*totals[edges+1], totals[edges]**2)
            assert observed == Fraction(k*m*(m-1), (k+1)*(m+1)*(m+2))
            ratios += 1
    return len(seen), ratios


if __name__ == "__main__":
    data = [check(n) for n in range(2, 11, 2)]
    print("assemblies, interior ratios", *map(sum, zip(*data, strict=True)))
