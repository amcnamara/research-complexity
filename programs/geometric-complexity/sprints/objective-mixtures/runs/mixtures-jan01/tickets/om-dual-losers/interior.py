"""Strict-factor controls on one line of the direct r=3 mixture simplex."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def dot(a, b):
    return sum(u*v for u, v in zip(a, b))


def control(n, J, gamma):
    # Tight masks {0,2,3} and {0,4,5}, with private pairs 23 and 45.
    # Use the zero-set pair {0,1} as a nonzero mode-01 word.
    rows = [(Q(i, n+1), 1-Q(i, n+1)) for i in range(1, n+1)]
    planes = [tuple(2*x-dot(v, v) for x in v) for v in rows]
    eta = Q(2, (n+1)**2)
    M = Q(2)
    b = n+2
    budget = eta**2/(32*J**2*b**2*M)
    tilt = budget/10
    mass = tilt*Q(comb(7, 3), comb(9, 3))/gamma
    p = Q(3*2, 9*8)
    lifted = [tuple((1-tilt)*x+tilt*p for x in v) for v in rows]
    gaps = [[dot(v, planes[i])-dot(v, z) for z in planes]
            for i, v in enumerate(lifted)]
    assert all(gaps[i][j] > eta/2 for i in range(n) for j in range(n) if i != j)
    assert 0 < mass < budget
    # Perturb the identity product on the gap table, then restore mass.
    e = mass/(100*b)
    a = [[x+e for x in row]+[mass/2-e*sum(row)-n*e*e, Q(1)] for row in gaps]
    c = [[int(i == j)+e for i in range(n)]+[Q(1), mass/2-e] for j in range(n)]
    assert min(map(min, a)) > 0 and min(map(min, c)) > 0
    assert all(dot(a[i], c[j]) == gaps[i][j]+mass
               for i in range(n) for j in range(n))
    for t in range(b):
        cap = max(col[t] for col in c)
        for row, col in zip(a, c):
            row[t] *= cap
            col[t] /= cap

    r, s = eta/(2*b), eta/(4*b*M)

    def state(values, hi):
        out = []
        old = False
        hits = []
        for i, x in enumerate(values):
            new = True if x >= hi else False if x <= hi/J else old
            if i and new != old:
                hits.append(x)
            out.append(new)
            old = new
        assert all(max(x, y) >= J*min(x, y) for x, y in zip(hits, hits[1:]))
        return out

    flags = [(state(x, r), state(y, s)) for x, y in zip(zip(*a), zip(*c))]
    for sides in product(range(2), repeat=b):
        words = list(zip(*(flag[o] for flag, o in zip(flags, sides))))
        assert len(set(words)) == n
    return 2**b


if __name__ == "__main__":
    print(sum(control(n, J, g) for n in (4, 8, 12)
              for J in (2, 10**25) for g in (1, 10**40)))
