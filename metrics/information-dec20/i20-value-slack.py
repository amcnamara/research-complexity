"""Rational controls for grouping and the two small-rate cases."""
from fractions import Fraction as F
from itertools import product


def row(a, b):
    return (1-a)*(1-b), (1-a)*b, a*(1-b), a*b


def tv(x, y):
    return sum(abs(a-b) for a, b in zip(x, y))/2


def primary():
    count = 0
    for p, q in product((F(k, 8) for k in range(4, 9)), repeat=2):
        # A primary guess may select either posterior bit. A fallback
        # is always valid. Couple the named primary bits to available flags.
        for i, j in product(range(3), repeat=2):
            x, y = [p, 1-p, 1][i], [q, 1-q, 1][j]
            mass = sum(a for a, (u, v) in zip(row(p, q), product(range(2), repeat=2))
                       if (i == 2 or u) and (j == 2 or v))
            assert x*y <= mass
            count += 1
    return count


def classes():
    weights = [F(i, 15) for i in (1, 2, 3, 4, 5)]
    props = (0, 0, 0, 1, 1)
    branches = [[F((k*x+3*x+2*k)%17, 17) for x in range(5)] for k in range(9)]
    groups = [[i for i, u in enumerate(props) if u == j] for j in range(2)]
    mass = [sum(weights[i] for i in indices) for indices in groups]
    grouped = []
    for v in branches:
        w = [sum(weights[i]*v[i] for i in part)/r for part, r in zip(groups, mass)]
        assert sum(x*y for x, y in zip(mass, w)) == sum(x*y for x, y in zip(weights, v))
        grouped.append(w)
    for g, h in product(range(2), repeat=2):
        for r in range(4):
            actual = sum(row(v[g], v[h])[r] for v in grouped)
            mixture = sum(weights[i]*weights[j]*row(v[i], v[j])[r]
                          for v in branches for i in groups[g] for j in groups[h])
            assert actual*mass[g]*mass[h] == mixture


def lift():
    # Two tags in one bin and a high-likelihood tail, plus a primary.
    t = F(1, 20)
    a = (F(1, 2), F(49, 100), F(1, 100))
    d = (a[0]*F(2, 5), a[1]*F(43, 100), F(1, 2))
    assert d[2]/a[2] > 1/t and abs(d[1]/a[1]-d[0]/a[0]) < t
    ideal = (*d, 1-sum(d))
    target = [x*y for x, y in product(ideal, repeat=2)]
    coarse = (0, 0, 1, 2)

    def collapse(law):
        result = [F(0)]*9
        for w, (u, v) in zip(law, product(coarse, repeat=2)):
            result[3*u+v] += w
        return result

    for rule in range(256):
        actual = [F(0)]*16
        for s, u in product(range(3), repeat=2):
            x, y = coarse[s], coarse[u]
            i = s if (rule >> (4*x+2*y)) & 1 else 3
            j = u if (rule >> (4*x+2*y+1)) & 1 else 3
            actual[4*i+j] += a[s]*a[u]
        excess = tv(actual, target)-tv(collapse(actual), collapse(target))
        assert 0 <= excess <= 4*t
    return rule+1


def rates():
    t = F(1, 1000)
    L = 2/t**2
    for R in [F(0), 1, t*L/2, t*L, 2*t*L, L]:
        if R >= t*L:
            h = (1-t)*R/(R+2)
            assert h >= 1-2*t and h*(R+2)/(1-t) == R
        else:
            assert 2*(R+2)/((1-t)*L) < 3*t


if __name__ == "__main__":
    classes()
    rates()
    print("Guess comparisons", primary(), "coarse pair rules", lift())
