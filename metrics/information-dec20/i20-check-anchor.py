"""Exact cyclic conditionals with two other unpinned triples in the test group."""
from fractions import Fraction as Q
from functools import reduce
from itertools import product
from operator import xor


def parity(t):
    return (-1)**t.bit_count()


def gate(w, i):
    return 1-2*(sum(j*(v & 1) for j, v in enumerate(w) if j != i) % len(w) == i)


def local(w):
    return sum(gate(w, j)*parity(t) for j, t in enumerate(w))


def rest(l):
    # Every other group has exactly one unpinned triple.
    z = [1]+[0]*7
    for g in range(1, l*l):
        w = [(i+g*g) % 8 for i in range(l)]
        out = [0]*8
        for t in range(8):
            w[g % l] = t
            out[reduce(xor, w)] = 2**(l+local(w))
        z = [sum(out[i]*z[i ^ t] for i in range(8)) for t in range(8)]
    assert min(z) > 0
    return z


def odds(w):
    return Q(w[0]*w[3]*w[5]*w[6], w[1]*w[2]*w[4]*w[7])


def check(l):
    z = rest(l)
    cases = 0
    mixed = 0
    for i in range(l):
        rows = []
        for a, b in product(range(8), repeat=2):
            w = [(3*j+i) % 8 for j in range(l)]
            w[(i+1) % l], w[(i+2) % l] = a, b
            for j, mass in enumerate(z):
                row = []
                for t in range(8):
                    w[i] = t
                    h = (j ^ reduce(xor, w)).bit_count()
                    row.append(mass * 2**(l+6+local(w)-2*h))
                assert odds(row) == Q(2)**(8*gate(w, i))
                rows.append(row)
        mixed += len(set(map(odds, rows))) == 2
        for anchor in range(8):
            actual = [sum(r[t ^ anchor] for r in rows) for t in range(8)]
            lifted = actual[:7]+[Q(0)]
            opposite = Q(0)
            for r in rows:
                v = [r[t ^ anchor] for t in range(8)]
                completed = Q(v[3]*v[5]*v[6], v[1]*v[2]*v[4])
                lifted[-1] += v[0]*completed
                opposite += v[7]*odds(v)
            assert odds(actual) == odds(lifted)*opposite/actual[7]
            cases += 1
    return cases, mixed


if __name__ == "__main__":
    checks = [check(l) for l in (3, 5, 7, 11)]
    print("anchor identities and two-sign positions", [sum(a) for a in zip(*checks)])
