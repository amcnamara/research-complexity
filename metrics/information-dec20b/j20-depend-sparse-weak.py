"""Exact checks for the sparse cubic transfer, without sampling or logs."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def basis(x):
    return [1, *x, *(i*j for i, j in combinations(x, 2))]


def replica_test():
    columns = ((1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1))
    rows = list(zip(*columns))
    assert all(prod(z) == 1 for z in rows)
    for t in rows:
        assert all(sum(a*b for a, b in zip(t, u)) == (-1 if t != u else 3)
                   for u in rows)
    for x in product([-1, 1], repeat=3):
        reps = [tuple(a*b for a, b in zip(x, r)) for r in rows]
        assert list(map(sum, zip(*(basis(r) for r in reps)))) == [4]+[0]*6
        for sign in (-1, 1):
            assert sum(sign*prod(r) for r in reps) == 4*sign*prod(x)

    # Distinct replica scores across two retained sites and one pinned site.
    coeff = [[(k+1)*(i+2)-2*i*i for i in range(len(basis(range(9))))]
             for k in range(4)]
    dot = lambda a, b: sum(x*y for x, y in zip(a, b))
    count = 0
    for pinned in product([-1, 1], repeat=3):
        masks = [t+t+tuple(j*k for j, k in zip(pinned, t)) for t in rows]
        collapsed = list(map(sum, zip(*[
            [a*b for a, b in zip(c, basis(m))] for c, m in zip(coeff, masks)
        ])))
        for first in product([-1, 1], repeat=6):
            before = sum(dot(c, basis([a*b for a, b in zip(first+(1, 1, 1), m)]))
                         for c, m in zip(coeff, masks))
            assert before == dot(collapsed, basis(first+(1, 1, 1)))
            count += 1
    return count


def activations(t):
    # t = exp(2 rho). Integer-power weights absorb the global scale.
    terms = [(1, (0, 1, 2)), (-1, (1, 2, 3)), (1, (0, 3, 4)),
             (-1, (2, 4, 5))]
    words = list(product([-1, 1], repeat=6))
    bg = {x: Q(2)**sum(c*b for c, b in zip(
        (j % 5 - 2 for j in range(len(basis(x)))), basis(x))) for x in words}
    joint = defaultdict(dict)
    mass = 0
    for x in words:
        valid = [e for sign, e in terms if sign*prod(x[i] for i in e) == 1]
        base = bg[x]*t**len(valid)
        total = 0
        for acts in product([0, 1], repeat=len(valid)):
            marks = tuple(e for e, f in zip(valid, acts) if f)
            pins = tuple((i, x[i]) for i in sorted(set().union(*marks)))
            weight = base*(1-1/t)**len(marks)/t**(len(valid)-len(marks))
            assert weight == bg[x]*(t-1)**len(marks)
            joint[marks, pins][x] = weight
            total += weight
        assert total == base
        mass += base
    assert mass == sum(sum(cell.values()) for cell in joint.values())
    for (_, pins), cell in joint.items():
        expected = {x: bg[x] for x in words if all(x[i] == a for i, a in pins)}
        assert cell.keys() == expected.keys()
        for x in expected:
            assert cell[x]*sum(expected.values()) == expected[x]*sum(cell.values())
    return len(joint), sum(map(len, joint.values()))


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Need assertions")
    print("quadratic substitutions", replica_test())
    results = [activations(t) for t in (Q(10001, 10000), Q(5, 4), Q(2), Q(9))]
    print("positive records and joint atoms", *map(sum, zip(*results)))
