"""Exact scalar identities and all groupings in a two-generator stress test."""
from fractions import Fraction
from itertools import combinations, product


def slopes():
    count = 0
    for v, bit in product((-8, 4), (0, 1)):
        gap = max(v, 0)-v*bit
        assert gap >= 0 and Fraction(max(v, 0)-gap, v) == bit
        a = [Fraction(1, 100), Fraction(3, 100), Fraction(7, 100)]
        a.append(-sum(a))
        for h, k in combinations([Fraction(i, 9) for i in range(10)], 2):
            diffs = []
            for m in a:
                def pay(x):
                    length = Fraction(1, 4)+m*x
                    assert 0 < length < 1
                    y = bit*length
                    return max(v, 0)*(length-y) + max(-v, 0)*y
                delta = (pay(k)-pay(h))/(k-h)
                assert delta == m*gap
                diffs.append(delta)
                count += 1
            assert not sum(diffs)
    return count


def groups(items):
    if not items:
        yield ()
        return
    a, rest = items[0], items[1:]
    for tail in groups(rest):
        yield ((a,),)+tail
    for i, b in enumerate(rest):
        for tail in groups(rest[:i]+rest[i+1:]):
            yield ((a,b),)+tail


def rows(partition, weights):
    # Labels 8 and 9 are compensating copies. Inactive bounds can
    # be dropped from the partition because their multipliers vanish.
    return [(sum(weights[i] for i in block if i < 4),
             sum(weights[i] for i in block if i >= 4))
            for block in partition if max(block) < 8]


def grouping():
    exact = equal = 0
    # A common normalization and constant intercepts can be inserted
    # after checking rank. The test uses four ascending copies per side.
    weights = tuple(2**(2**i) for i in range(8))
    for partition in groups(tuple(range(10))):
        matrix = rows(partition, weights)
        assert any(a*d != b*c for (a,b),(c,d) in combinations(matrix, 2))
        outputs = {tuple(a*x+b*y for a,b in matrix)
                   for x,y in product((0,4),(0,8))}
        assert len(outputs) == 4
        equal_rows = rows(partition, (1,)*8)
        if all(a*d == b*c for (a,b),(c,d) in combinations(equal_rows, 2)):
            equal += 1
        exact += 1
    assert equal
    return exact, equal


if __name__ == "__main__":
    n, e = grouping()
    print(slopes(), "subsegment payments,", n, "partitions with full rank,",
          e, "rank losses with equal slopes")
