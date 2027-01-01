"""Exact small checks for the binary free sum comparison. No asymptotic input."""
from fractions import Fraction
from itertools import combinations, product, permutations
from math import factorial, log2, floor

def affine_rank(words):
    basis = {}
    for w in words:
        v = list(map(Fraction, (1, *w)))
        for i in range(len(v)):
            a = v[i]
            if not a:
                continue
            if i not in basis:
                basis[i] = [x/a for x in v]
                break
            v = [x-a*y for x, y in zip(v, basis[i])]
    return len(basis)


# m=3 triangular tags with weights (1,1,1,3).
# The two extra singleton tags and one extra size-two tag are intentional.
def prefix(order):
    tags = {0: [(0, 0, 0, 0)], 1: [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0)],
            2: [(1, 1, 1, 0), (0, 0, 0, 1)], 3: [(1, 1, 1, 1)]}
    for x in product((0, 1), repeat=3):
        k = sum(x)
        for y in tags[k]:
            v = (1-x[0], *x[1:], 1-y[0], *y[1:])
            gap = sum((order.index(i)+1)*x[i] for i in range(3)) - k*(k+1)//2
            yield v, Fraction(gap, order.index(0))


# The four-vertex odd-component hull is the union of four coordinate
# three-cubes. One vertex is isolated, with arbitrary edges on the other three.
edges = list(combinations(range(4), 2))
def odd(matching):
    for w in product((0, 1), repeat=6):
        if any(all(not x for x, e in zip(w, edges) if i in e) for i in range(4)):
            yield w, 1-sum(x for x, e in zip(w, edges) if e in matching)


def free_sum(parts):
    widths = [len(next(iter(p))) for p in parts]
    result = {}
    for i, p in enumerate(parts):
        assert p[(0,) * widths[i]] == 1
        assert affine_rank(p) == widths[i]+1
        assert affine_rank(w for w, x in p.items() if x == 0) == widths[i]
        for x, slack in p.items():
            w = (0,)*sum(widths[:i]) + x + (0,)*sum(widths[i+1:])
            assert result.setdefault(w, slack) == slack >= 0
    return result


def tests():
    choices = [order for order in permutations(range(3)) if order[0] != 0]
    ms = [(a, b) for a, b in combinations(edges, 2) if set(a).isdisjoint(b)]
    traces = set()
    for pi, a, b in product(choices, ms, ms):
        S = free_sum([dict(prefix(pi)), dict(odd(a)), dict(odd(b))])
        faces = frozenset(w for w, x in S.items() if x == 0)
        assert affine_rank(S) == 20 and affine_rank(sorted(faces)) == 19
        assert (1, 0, 0, 1, 0, 0, 0)+(0,)*12 in faces
        traces.add(faces)
    assert len(traces) == factorial(3)*2//3*3**2
    print("Facets", len(traces), "vertices", len(S), "dimension", 19)
    # Exact floor checks at powers of two without allocating a large table.
    for k in range(5, 100):
        m = 2**k
        ex = range(floor(log2(k))+1)
        rs = [2*(2**j)*k for j in ex]
        counts = [m//(2**j*r**2) for j, r in zip(ex, rs)]
        assert sum(c*r**2 for c, r in zip(counts, rs)) < 2*m
        assert max(rs) <= 2*k*k
    print("Dimension checks", 95)


if __name__ == "__main__":
    tests()
