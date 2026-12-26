"""Direct n=7 placement test. No profile approximation or kernel evaluation."""

from collections import defaultdict
from fractions import Fraction
from itertools import permutations, product
from math import factorial

from profiles import template, concatenate


def anchored_counts():
    # m=2 gives Q(z)=z^3. Count every labeled placement in X - 5 D_3.
    templates = [(c, concatenate((5, template(5, q)), (2, [(0, 1)])))
                 for q, c in [(844, -5), (10, 5), (12, -5), (41, 5), (76, 1)]]
    templates.extend((c, concatenate((3, template(3, 2)), (4, template(4, q))))
                     for q, c in [(4, -5), (0, 5)])
    counts = defaultdict(int)
    total = 0
    for c, (n, edges) in templates:
        for p in permutations(range(n)):
            graph = frozenset((p[i], p[j]) for i, j in edges)
            assert {j for i, j in graph} == set(range(7))
            total += c
            if {(0, 1), (1, 2), (2, 0)} <= graph:
                counts[graph] += c
    assert total == factorial(7)
    return {g: v for g, v in counts.items() if v}


def without_replacement(allowed):
    # b(x) is the combined one-slot contribution of both cycles in B.
    # allowed[x] marks which vertices of the triangle must beat outsider x.
    b = [sum(not s & a for s in range(1, 7)) for a in allowed]  # 3 b(x)
    z = [int(a == 0) for a in allowed]
    return Fraction(5 * sum(b[i]*z[j]*(1-z[k]*z[l])
                            for i, j, k, l in permutations(range(4))), 3*24)


if __name__ == '__main__':
    counts = anchored_counts()

    def load(test):
        return Fraction(70 * sum(v for g, v in counts.items() if g >= test), factorial(7))

    assert load(set()) == 0
    assert load({(3, 0)}) == -5
    assert load({(3, 4), (4, 5), (5, 3)}) == Fraction(-5, 2)
    print('C_7 times Y on bare, incoming edge, disjoint cycle:', 0, -5, '-5/2')
    for required in product(range(8), repeat=4):
        test = {(i, x+3) for x, a in enumerate(required) for i in range(3) if a >> i & 1}
        assert load(test) == without_replacement(required)
    print('all 4096 outward refinements agree with sampling without replacement')
