"""Finite checks of the section proof, using small admissible parameter sets."""
from itertools import product, combinations
from fractions import Fraction as F


def sign(j, x):
    return 1 - 2*((j & x).bit_count() % 2)


def fibers():
    # Six sign coordinates. All nonzero combinations of these two forms
    # on the three selected positions have weight two.
    labels = [j for j in range(64) if 2 <= j.bit_count() <= 3]
    signs = {j: [sign(j,x) for x in range(64)] for j in labels}
    tests = nonconstant = 0
    for j in labels:
        s0,s1,s2 = [i for i in range(6) if not (j >> i) & 1][:3]
        q = [(int(sign((1<<s0)+(1<<s2),x) < 0) +
              2*int(sign((1<<s1)+(1<<s2),x) < 0)) for x in range(64)]
        assert [q.count(a) for a in range(4)] == [16]*4
        for z in range(16):
            signals = [0]*64
            for g in range(2):
                bits = [(z >> (2*g+t)) & 1 for t in range(2)]
                mask = [bits[0], bits[1], bits[1], 0]
                for x, value in enumerate(q):
                    signals[x] += (4**g)*signs[j][x]*mask[value]
            for j2 in labels:
                value = sum(a*b for a,b in zip(signs[j2], signals, strict=True))
                assert value == (16*z if j == j2 else 0)
                if j2 != j and any(signs[j][i]*signs[j2][i] < 0 for i in range(64)):
                    nonconstant += 1
                tests += 1
    return tests, nonconstant


def coordinates(w):
    # Two sign coordinates, two singleton labels. Each label uses its
    # own complementary position and one payload bit.
    x, z, r, u = w[:2], w[2:4], w[4:6], w[6:]
    primary = (sum(x)-1)**2 + (sum(z)-1)**2
    secondary = sum(r[j]*(1-z[j]) for j in range(2))
    ys = []
    final = 0
    for i in range(4):
        a = sum(z[j] for j in range(2) if sign(1<<j,i) == 1)
        b = sum(r[j] for j in range(2) if not (i & (1<<(1-j))))
        final += a*b-2*a*u[i]-2*b*u[i]+3*u[i]
        ys.append(2*u[i]-b)
    penalty = 100*(4*primary+secondary)+final
    assert penalty >= 0
    vals = [F(sum(sign(1<<j,i)*ys[i] for i in range(4)),2) for j in range(2)]
    linear = tuple(xi*v for xi in x for v in vals)
    pairs = tuple(xi*zj for xi in x for zj in z)
    return (-sum(v*v for v in vals)-100*penalty, *linear, *pairs)


def quadratics():
    # Recover each price vector by interpolation from ordinary singles and
    # doubletons, then check every word, including those with invalid selectors.
    words = list(product((0,1), repeat=10))
    rows = {w:coordinates(w) for w in words}
    def value(*s):
        return rows[tuple(int(i in s) for i in range(10))]
    zero = value()
    first = [[x-y for x,y in zip(value(i),zero)] for i in range(10)]
    second = {(i,j):[a-b-c-d for a,b,c,d in zip(value(i,j), first[i], first[j],zero)]
              for i,j in combinations(range(10),2)}
    for w, row in rows.items():
        on = [i for i,entry in enumerate(w) if entry]
        for l, exact in enumerate(row):
            reconstructed = (zero[l] + sum(first[i][l] for i in on) +
                             sum(second[p][l] for p in combinations(on,2)))
            assert exact == reconstructed
    faces = set()
    for v in product((0,1),repeat=4):
        winners = []
        for w,row in rows.items():
            score = row[0] + sum(2*v[i]*row[i+1]-v[i]**2*row[i+5] for i in range(4))
            assert score <= 0
            if score == 0:
                assert sum(w[:2]) == sum(w[2:4]) == 1
                winners.append(row)
        assert len(winners) == 4
        face = frozenset(winners)
        assert len(face) == 4 and face not in faces
        faces.add(face)
    return len(words), len(faces)


if __name__ == "__main__":
    print("sign readings, off-axis readings", fibers())
    print("all words, distinct exposed faces", quadratics())
