"""Exact posterior, subset matching, and sparse sample controls."""
from fractions import Fraction as F
from itertools import product, combinations
from collections import defaultdict


def hall():
    # Pair slots 0..3. For three positions in a uniform supply table
    # compare all cuts with an explicit maximum partial matching.
    supplies = [sum(1 << (2*i+j) for i in range(2) if s >> i & 1
                    for j in range(2) if t >> j & 1)
                for s, t in product((1, 2, 3), repeat=2)]
    count = 0
    for slots in combinations(supplies, 3):
        for target in product(range(4), repeat=3):
            best = max(sum(int((slots[k] >> target[i]) & 1) for k, i in enumerate(p))
                       for p in product(range(3), repeat=3) if len(set(p)) == 3)
            loss = max(sum((h >> i) & 1 for i in target)
                       -sum(bool(h & s) for s in slots) for h in range(16))
            assert loss == 3-best
            count += 1
    return count


def frequent():
    # Skew test priors and independently emitted noisy records.
    # Opposite records may affect each selected answer.
    t = F(1, 5)
    support = [(0, 1), (1, 2), (3,), (1, 3)]
    w = [F(1, 20), F(2, 20), F(3, 20), F(14, 20)]
    joint = defaultdict(F)
    for x, s in product(range(4), repeat=2):
        joint[x, s] = w[x]*(F(1, 2) if x == s else F(1, 6))
    lists = []
    for s in range(4):
        den = sum(joint[x, s] for x in range(4))
        table = [sum(joint[x, s] for x in range(4) if z in support[x])/den
                 for z in range(4)]
        lists.append({z for z in range(4) if table[z] >= t})
        assert len(lists[-1]) <= 2/t
    worst = 0
    for a, b in product(range(4), repeat=2):
        misses = F(0)
        for x, y, s, u in product(range(4), repeat=4):
            j, k = (s+a*u) % 4, (u+b*s) % 4
            if ((j in support[x] and j not in lists[s]) or
                    (k in support[y] and k not in lists[u])):
                misses += joint[x, s]*joint[y, u]
        assert misses <= 2*t
        worst = max(worst, misses)
    assert worst > 0
    return worst


def potential():
    def norm(p):
        return sum(x*x for x in p)
    count = 0
    for first, second in product(product(range(4), repeat=2), repeat=2):
        mid = [F(0)]*4
        new = [F(0)]*4
        growth = F(0)
        for x, y in zip(first, second):
            mid[x] += F(1, 2)
            new[x | y] += F(1, 2)
            growth += F((x | y).bit_count()-x.bit_count(), 2)
        assert norm(mid)-norm(new) <= 4*growth
        count += 1
    return count


def fourth():
    for v in product((-1, 0, 1), repeat=4):
        mean = sum(sum(x*y for x, y in zip(v, signs))**4
                   for signs in product((-1, 1), repeat=4))//16
        assert mean <= 3*sum(x*x for x in v)**2


if __name__ == "__main__":
    print("Hall comparisons", hall(), "misses", frequent(), "updates", potential())
    fourth()
