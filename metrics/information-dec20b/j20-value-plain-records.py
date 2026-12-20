"""Check empirical likelihood normalization and the two sampled positions."""
from fractions import Fraction as F
from itertools import product
from math import log, prod

alphabet = range(3)
proposal = (F(1, 6), F(1, 2), F(1, 3))
rows = [(F(1), 0, 0), (0, F(1, 4), F(3, 4)), proposal, (F(1, 3), F(2, 3), 0)]


def psi(w):
    return (w*log(w) if w else 0) - w + 1


def normalize(y):
    delta = sum(y)-len(y)
    if not delta:
        return y
    room = [max(0, z-1) if delta > 0 else max(0, 1-z) for z in y]
    result = [z-delta*d/sum(room) for z, d in zip(y, room)]
    assert sum(result) == len(y)
    assert sum(abs(z-w) for z, w in zip(result, y)) == abs(delta)
    assert all(psi(z) <= psi(w)+1e-12 for z, w in zip(result, y))
    return result


def test(m, bound):
    samples = list(product(alphabet, repeat=m))
    probabilities = [prod(proposal[u] for u in s) for s in samples]
    items = []
    for row in rows:
        clipped = [min(F(bound), F(p)/q) for p, q in zip(row, proposal)]
        laws = []
        for s in samples:
            weights = [clipped[u] for u in s]
            fixed = normalize(weights)
            a = [sum((weights[i] for i, u in enumerate(s) if u == z), F(0))/m
                 for z in alphabet]
            b = [sum((fixed[i] for i, u in enumerate(s) if u == z), F(0))/m
                 for z in alphabet]
            laws.append((a, b))
        items.append(([w*q for w, q in zip(clipped, proposal)], laws))
    for (first, one), (second, two) in product(items, repeat=2):
        raw, actual = [F(0)]*9, [F(0)]*9
        excess = F(0)
        for p, (a, c), (b, d) in zip(probabilities, one, two):
            excess += p*(max(0, sum(a)-1)*sum(b)+max(0, sum(b)-1))
            for i, j in product(alphabet, repeat=2):
                raw[3*i+j] += p*a[i]*b[j]
                actual[3*i+j] += p*c[i]*d[j]
        assert sum(actual) == 1
        lost = F(0)
        for i, j in product(alphabet, repeat=2):
            off = F(m-1, m)*first[i]*second[j]
            diagonal = first[i]*second[j]/(m*proposal[i]) if i == j else 0
            assert raw[3*i+j] == off+diagonal
            lost += max(0, off-actual[3*i+j])
        assert lost <= excess
    return len(samples)*len(rows), len(rows)**2


if __name__ == "__main__":
    trials = [test(m, cap) for m in (2, 3, 4) for cap in (F(3, 2), 2, 6)]
    print("List rows and ordered pair checks:", tuple(map(sum, zip(*trials))))
