"""Rational entropy margins and exact tests of the four-column calculation."""
from fractions import Fraction as F
from math import comb

from bounds import cost, log_pos


def margins():
    # cost(n,k) = n H(k/n) with natural logarithms.
    tree = F("1.99")
    residue = F(".75")
    assert log_pos(F(2))[1] < F(".694")
    assert cost(tree, F(".4"), False) > F(".99")
    assert cost(tree, F(".45"), False) > F("1.06")
    assert (cost(tree, F(".20"), False) +
            cost(residue, F(".55"), False)) > F("1.08")
    assert (cost(F(3), F(".002")) +
            cost(F("1.002"), F(".002"))) < F(".033")
    lower_load = cost(F(2), F(".251")) + cost(residue, F(".199"))
    assert lower_load < F("1.19")
    assert (cost(tree, F(".327"), False) +
            cost(residue, F(".123"), False)) > F("1.22")
    print("natural log rate bounds: .694, .99, 1.06, 1.08, .033, 1.19, 1.22")


def moves(q, j, a, d, m, y):
    """Return signed counts and incidences. All errors are in weighted units."""
    assert sum(y) == j*d-m and m % q == 0
    first = [1] + [0]*(len(y)-1)
    updates = {}
    u = (a+1)*d-m
    v = m-a*d
    t = [(j-a)*u*x for x in first]
    for s, c, b in [(a, u, t), (a+1, v, [x-z for x, z in zip(y, t)])]:
        size = comb(q, s)
        count = round(F(c, size))
        tail = [round(F(x, size)) for x in b[1:]]
        inc = [(j-s)*count-sum(tail), *tail]
        updates[s] = count, inc
        d -= count*size
        m -= count*s*size
        y = [x-size*z for x, z in zip(y, inc)]
    assert m % q == 0 and sum(y) == j*d-m
    single = [(j-1)*(m//q)*x for x in first]
    updates[1] = m//q, single
    updates[0] = d-m, [x-q*z for x, z in zip(y, single)]
    return updates


def check():
    cases = 0
    for q in range(4, 16):
        for a in range(2, q-1):
            for j in (q, q+5):
                for d in range(-3, 4):
                    for multiplier in range(-4, 5):
                        m = q*multiplier
                        y = [j*d-m+q, -2*q, q]
                        data = moves(q, j, a, d, m, y)
                        assert all(sum(b) == (j-s)*c for s, (c, b) in data.items())
                        assert sum(comb(q, s)*c for s, (c, _) in data.items()) == d
                        assert sum(s*comb(q, s)*c for s, (c, _) in data.items()) == m
                        for i, x in enumerate(y):
                            assert sum(comb(q, s)*b[i] for s, (_, b) in data.items()) == x
                        cases += 1
    print("signed count, moment and incidence corrections", cases)


if __name__ == "__main__":
    margins()
    check()
