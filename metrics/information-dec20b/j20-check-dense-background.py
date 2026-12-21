"""Small hostile controls for a signed bond and zero-field clique."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import exp, log, prod


def leakage():
    # One ferromagnetic bond across two triples, exp(2a)=7.
    kept_hidden = Counter()
    rejected_exposed = Counter()
    full = 0
    for x in product((-1, 1), repeat=6):
        sat = x[0] == x[3]
        triple = prod(9 if prod(x[j:j+3]) == 1 else 8 for j in (0, 3))
        mass = triple * (7 if sat else 1)
        full += mass * 7
        key = (x[0], x[3])
        kept_hidden[key] += mass * (1 if sat else 7)
        rejected_exposed[key] += mass * (0 if sat else 6)
    assert len(set(kept_hidden.values())) == 1
    assert rejected_exposed[1, 1] == rejected_exposed[-1, -1] == 0
    assert rejected_exposed[1, -1] == rejected_exposed[-1, 1] > 0
    # A rival concentrated on an aligned word has a different blank probability.
    assert Fraction(sum(kept_hidden.values()), full) == Fraction(1, 4) != Fraction(1, 7)
    print("blank and rejected tables", list(kept_hidden.values()),
          list(rejected_exposed.values()))


def clique(d):
    # exp(2J)=7 < exp(2), exp(2rho)=9/8, p=1-exp(-8rho).
    coins = Fraction(9**4 - 8**4, 9**4)
    corners, xy = Counter(), Counter()
    for x in product((-1, 1), repeat=3*d):
        blocks = [x[3*j:3*j+3] for j in range(d)]
        spins = tuple(s for a, b, _ in blocks for s in (a, -b))
        r = spins.count(1)
        bonds = d*(2*d-1)-r*(2*d-r)
        w = 7**bonds * prod(9 if prod(t) == -1 else 8 for t in blocks)
        corners[tuple(j for j, t in enumerate(blocks) if t == (-1,)*3)] += w
        xy[spins] += w
    for spins, v in xy.items():
        r = spins.count(1)
        assert v == 17**d * 7**(d*(2*d-1)-r*(2*d-r))
    total = sum(corners.values())
    alpha = Fraction(sum(v for s, v in corners.items() if 0 in s), total)
    assert 0 < alpha < exp(-d)
    joint, marginal = {}, Counter()
    for c, v in corners.items():
        for bits in product((0, 1), repeat=len(c)):
            k = tuple(j for j, flag in zip(c, bits) if flag)
            mass = Fraction(v, total) * coins**len(k) * (1-coins)**(len(c)-len(k))
            joint[c, k] = mass
            marginal[k] += mass
    assert sum(marginal.values()) == 1
    # Integer masses above are exact. Information densities below use floating point.
    info = neg = 0.
    for (c, k), v in joint.items():
        term = float(v) * log(v * total / (corners[c]*marginal[k]))
        info += term
        neg += max(-term, 0.)
    upper = d * float(coins*alpha) * (1-log(alpha))
    assert 0 <= info <= upper and neg <= exp(-1)
    print(d, "corner, information, upper", float(alpha), info, upper)


if __name__ == "__main__":
    leakage()
    for d in range(2, 6):
        clique(d)
