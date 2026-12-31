"""Exact test of one fixed decoder over every small region of 27 labels.

The example checks the finite mechanism. Only ten requests are used.
It is outside the size hypotheses of the asymptotic random construction.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations


def subsets(n, k):
    for size in range(k + 1):
        yield from combinations(range(n), size)


def mask(indices):
    return sum(1 << i for i in indices)


def independent(rows):
    """Integer row operations preserve rank over the reals."""
    basis = {}
    for row in rows:
        for j in range(len(row)):
            value = row[j]
            if value:
                if j not in basis:
                    basis[j] = row
                    break
                v = basis[j]
                row = [v[j]*x - value*y for x, y in zip(row, v)]
        else:
            return False
    return True


def slot(v, x):
    return 5*v + x if v < 5 else 5*x + v-5


def request(v):
    return 1, v, v*(v-1)


def decoder(v, t):
    row = [0]*27
    for x in range(5):
        row[slot(v, x)] = x**t
    return tuple(row)


rows = [[decoder(v, t) for t in range(3)] for v in range(10)]
lists = [mask(slot(v, x) for x in range(5)) for v in range(10)]


def neighborhood(group):
    result = 0
    for v in group:
        result |= lists[v]
    return result


# Check the entire region minimization, then every residual pair,
# including pairs for which no single list alone captures a direction.
groups = [(b, neighborhood(b)) for b in subsets(10, 4)]
pairs = [(b, n) for b, n in groups if 0 < len(b) <= 2]


@lru_cache(maxsize=None)
def restricted(group, visible):
    indices = [i for i in range(27) if visible >> i & 1]
    answer = independent([[row[i] for i in indices] for v in group for row in rows[v]])
    # Two lists share at most one edge. For a union of at least six
    # available coordinates, one block has three private coordinates.
    # Its Vandermonde minor is invertible. Then use the second block.
    necessary = (len(indices) >= 3*len(group)
                 and all((lists[v] & visible).bit_count() >= 3 for v in group))
    assert answer == necessary
    return answer


def region_test():
    counts = [0, 0, 0]
    blocks = 0
    for sample in subsets(27, 4):
        r = mask(sample)
        value, size, group, support = min(
            ((r | n).bit_count() - 3*len(b), len(b), b, n) for b, n in groups)
        assert value <= len(sample) and size <= 2
        counts[size] += 1
        # Every active block can be prescribed arbitrarily. Nine unused
        # coordinates can fill the ambient space after these assignments.
        assert restricted(group, support) and 27 - support.bit_count() >= 9
        for v, s in enumerate(lists):
            if (s & ~r).bit_count() < 3:
                assert v in group
        for b, n in pairs:
            if all(v not in group for v in b):
                assert restricted(b, n & ~(r | support)), (sample, group, b)
                blocks += 1
    print("regions by minimizer size", counts, "residual blocks", blocks,
          "distinct rank tests", restricted.cache_info().misses)


def cancellation():
    # Adjacent vertices share edge zero. No single request hits the sample.
    r = mask([1, 2, 5, 10])
    assert all((s & ~r).bit_count() >= 3 for s in lists)
    assert all(restricted((v,), s & ~r) for v, s in enumerate(lists))
    z = (12, -7, 1)
    combined = [sum(z[t]*(rows[0][t][i] - rows[5][t][i]) for t in range(3))
                for i in range(27)]
    assert mask(i for i, a in enumerate(combined) if a) == r
    assert [combined[i] for i in [1, 2, 5, 10]] == [6, 2, -6, -2]
    assert not restricted((0, 5), (lists[0] | lists[5]) & ~r)
    # A concrete common witness for this region. Interpolate at x=1,2,3
    # on each of the two lists, leaving their intersection unused.
    d = [[Fraction(0)]*9 for _ in range(27)]
    for v in (0, 5):
        for x in (1, 2, 3):
            a, b = [y for y in (1, 2, 3) if y != x]
            coeff = [a*b, -(a+b), 1]
            d[slot(v, x)] = [Fraction(w*c, (x-a)*(x-b))
                             for w in request(v) for c in coeff]
        for t in range(3):
            for j in range(9):
                assert sum(rows[v][t][i]*d[i][j] for i in range(27)) == (
                    request(v)[j//3] if j % 3 == t else 0)
    spare = [i for i in range(27) if all(
        not (lists[v] >> i & 1) for v in (0, 5))][:9]
    for j, i in enumerate(spare):
        d[i][j] = 1
    assert len(spare) == 9 and independent([d[i] for i in spare])
    for j in range(9):
        assert sum(combined[i]*d[i][j] for i in range(27)) == (
            (request(0)[j//3]-request(5)[j//3])*z[j % 3])
    print("four-label cancellation verified on nine units, individual hits 0")


def global_failure():
    assert all(0 <= x < 3**4 for v in range(10) for x in request(v))
    for i in range(27):
        assert sum(rows[v][0][i] for v in range(5)) == sum(
            rows[v][0][i] for v in range(5, 10))
    totals = [sum(request(v)[1] for v in side) for side in (range(5), range(5, 10))]
    assert totals == [10, 35]
    print("same coefficient sum, incompatible first-output targets", totals)


if __name__ == "__main__":
    region_test()
    cancellation()
    global_failure()
