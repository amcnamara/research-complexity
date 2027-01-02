"""Recovery of rare sets by one or two thresholded rows of exact arrays."""
from fractions import Fraction as Q
from itertools import combinations
from random import Random

from paid import decode, encoding


def check_law(name, s, groups, width):
    # Complete by a fixed common pool of heavy labels, leave other labels unused.
    # Mix in uniform masks and a large baseline on the pool to make every
    # active option rare, even for very unbalanced original weights.
    import collections
    masses = collections.Counter()
    total = sum(groups.values())
    pool = list(range(s, 2*s))
    for A, weight in list(groups.items()) + [(frozenset(), 48*total)]:
        assert max(A, default=0) < s
        for e in combinations(sorted(list(A) + pool[:s-len(A)]), 2):
            masses[e] += weight
    uniform = Q(s-1, 3*(3*s-1))
    z = {e: Q(99, 100)*masses[e]/(49*total)+uniform/100
         for e in combinations(range(3*s), 2)}
    rng = Random(s)
    labels = list(range(3*s))
    rng.shuffle(labels)
    data = decode(s, encoding({tuple(sorted(labels[i] for i in e)): v
                               for e, v in z.items()}, 2**83 + 1))
    R = set(range(3*s)) - data[3]
    assert R == set(labels[:s] + labels[2*s:])
    found = 0
    for original in groups:
        A = {labels[i] for i in original}
        choices = []
        for u in A:
            values = {v: data[2][tuple(sorted((u, v)))] for v in R-{u}}
            floor = min(values[v] for v in A-{u})
            choices.append({u} | {v for v in values if values[v] >= floor})
        needed = next((t for t in range(1, width+1)
                       if any(set.intersection(*S) == A
                              for S in combinations(choices, t))), None)
        if width:
            assert needed and needed <= width
            if name == 'crossing':
                assert needed == 2
            found += 1
        else:
            assert all(set(A) < row for row in choices)
            assert set(A) < set.intersection(*choices)
    print(name, 'groups', len(groups), 'recovered', found)


if __name__ == '__main__':
    for m, p in [(3, 2), (2, 6), (1, 16)]:
        check_law('cells', m*p, {frozenset(range(i*p, i*p+p)): 1
                                 for i in range(m)}, 1)
    nested = {frozenset(range(j, j+w)): 1+w+j
              for w in (6, 12, 24) for j in range(0, 48, w)}
    check_law('nested', 48, nested, 1)
    side = 6
    rows = [frozenset(side*i+j for j in range(side)) for i in range(side)]
    cols = [frozenset(side*i+j for i in range(side)) for j in range(side)]
    check_law('crossing', side**2, dict.fromkeys(rows+cols, 1), 2)
    check_law('dense', 12, {frozenset(range(12))-{i}: 1 for i in range(12)}, 0)
