"""A growing tree of correlated, noninterchangeable groups with split ties."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from sections import binary, encoding, run


def build(b, q):
    s = 2*b*q
    rare, markers, pool = range(s), range(s, 2*s), range(2*s, 3*s)
    v = [2*(x % q)-q+1 for x in rare]
    A = 4*q*q

    def weight(i, j):
        a, c = i//q, j//q
        if a == c:
            return A+v[i]+v[j]
        if a//2 == c//2:
            return A-Q(q-2, q)*(v[i]+v[j])+v[i]*v[j]
        return Q(A)

    y = {e: weight(*e) for e in combinations(rare, 2)}
    mass = sum(y.values())
    incidence = Q(2*mass, s)
    for i in rare:
        assert sum(x for e, x in y.items() if i in e) == incidence
        for j in markers:
            y[i, j] = incidence/s
        for j in pool:
            y[i, j] = incidence*Q(s-3, s)
    for i in markers:
        for j in pool:
            y[i, j] = mass*Q(s-3+2*(s-2), s*s)
    for e in combinations(markers, 2):
        y[e] = mass/comb(s, 2)
    for e in combinations(pool, 2):
        y[e] = mass*Q(comb(s-3, 2)+comb(s-2, 2), comb(s, 2))
    assert min(y.values()) > 0
    assert sum(y.values()) == 2*mass*comb(s, 2)
    fields = encoding(y)
    assert all(any(y[min(i, x), max(i, x)] != y[min(j, x), max(j, x)]
                   for x in rare if x not in (i, j)) for i, j in combinations(rare, 2))
    groups = [binary(range(i*q, (i+1)*q)) for i in range(2*b)]
    joined = binary((groups[i], groups[i+1]) for i in range(0, 2*b, 2))
    forest = [joined, binary(markers), binary(pool)]
    return s, fields, forest


def verify(b, q):
    s, fields, forest = build(b, q)
    val, counts = run(s, fields, forest=forest)
    assert val == 0 and counts['interior'] > 0 and counts['positive'] == 0
    z = {e: p-v for e, (p, v) in fields.items()}
    mass = Q(sum(z.values()), comb(s, 2))
    moved = dict(fields)
    # The tie takes all markers and option zero.
    for e, sign in [((0, 2*s), 1), ((1, s), 1), ((0, s), -1), ((1, 2*s), -1)]:
        p, v = fields[e]
        moved[e] = p+int(sign > 0), v+int(sign < 0)
    bad, _ = run(s, moved, forest=forest)
    assert bad*mass <= -1
    print('bundle pairs, length, slots, interior mixtures, final tests',
          b, q, s, counts['interior'], counts['final'])


if __name__ == '__main__':
    for shape in [(1, 6), (3, 4), (4, 5)]:
        verify(*shape)
