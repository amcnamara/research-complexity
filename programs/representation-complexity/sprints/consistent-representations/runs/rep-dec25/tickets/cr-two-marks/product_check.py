"""Exact finite checks for (10)-(17). Python 3.10+, standard library only."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb, prod
from random import Random


def central(n):
    return comb(n, n//2)


def binomial_mass(n):
    return Q(central(n), 1 << n)


def blocks(sizes):
    output = []
    start = 0
    for r in sizes:
        output.append(((1 << r)-1) << start)
        start += r
    return output


def cell(word, parts):
    return sum(((word & block).bit_count() % 2) << j for j, block in enumerate(parts))


def bound(sizes):
    return prod(map(central, sizes))


def weight_table(n, rng):
    """Dense, arbitrary signed linear and pair terms. A constant makes all powers integral."""
    values = [-4, -3, -1, 1, 2, 3]
    terms = [(1 << i, rng.choice(values)) for i in range(n)]
    terms += [((1 << i) | (1 << j), rng.choice(values)) for i, j in combinations(range(n), 2)]
    scores = [sum(h * (-1)**((mask & x).bit_count() % 2) for mask, h in terms)
              for x in range(1 << n)]
    return [1 << (s-min(scores)) for s in scores]


def level_table(sizes):
    parts = blocks(sizes)
    scores = [sum(((x & block).bit_count() - r//2)**2
                  for r, block in zip(sizes, parts)) for x in range(1 << sum(sizes))]
    return [1 << (12*(max(scores)-s)) for s in scores]


def remove(words, masses, labels, budget):
    """Test (11) by its equivalent sorted-tail criterion and produce (12)."""
    by_cell = Counter()
    for i in words:
        by_cell[labels[i]] += masses[i]
    total = sum(by_cell.values())
    for c, a in by_cell.items():
        atoms = sorted((masses[i] for i in words if labels[i] == c), reverse=True)
        assert sum(atoms[budget:]) <= total-a
    heavy = max(by_cell, key=by_cell.get)
    excess = max(0, 2*by_cell[heavy]-total)
    fractions = dict.fromkeys(words, Q(0))
    for x in sorted((x for x in words if labels[x] == heavy), key=masses.__getitem__, reverse=True):
        if not excess:
            break
        amount = min(excess, masses[x])
        fractions[x] = Q(amount, masses[x])
        by_cell[heavy] -= amount
        excess -= amount
    assert not excess and sum(fractions.values()) <= budget
    assert 2*max(by_cell.values()) <= sum(by_cell.values())
    return fractions


def subwords(mask):
    return [x for x in range(mask+1) if x & mask == x]


def paired(sizes, f):
    """All cells, even disagreement masks and distinct cap breakpoints."""
    B = bound(sizes)
    parts = blocks(sizes)
    words = range(len(f))
    labels = [cell(x, parts) for x in words]
    cells = sorted(set(labels))
    caps = sorted(set(f))
    remove(words, f, labels, B)
    by_cell = {c: [i for i in words if labels[i] == c] for c in cells}
    a = {(c, t): sum(min(f[i], t) for i in by_cell[c]) for c in cells for t in caps}
    b = {c: sum(f[i] for i in words if labels[i] != c) for c in cells}
    br = Counter()
    cuts = 0
    budget_sum = 0
    fractional = 0
    for mask in words:
        if labels[mask]:
            continue
        cuts += 1
        other = (len(f)-1) ^ mask
        u, v = subwords(mask), subwords(other)
        d = [(mask & m).bit_count() for m in parts]
        r = [n-k for n, k in zip(sizes, d)]
        cost = bound(d)*bound(r)
        budget_sum += cost
        paired_mass = [f[x]*f[x ^ mask] for x in words]
        # Rank one after rearrangement by agreeing and disagreeing sites.
        assert all(paired_mass[x]*paired_mass[0] ==
                   paired_mass[x & mask]*paired_mass[x & other] for x in words)
        alpha = remove(u, paired_mass, labels, bound(d))
        beta = remove(v, paired_mass, labels, bound(r))
        frac = [alpha[x & mask]*beta[x & other] for x in words]
        fractional += sum(0 < h < 1 for h in frac)
        assert sum(frac) <= cost
        rem = Counter()
        for x in words:
            rem[labels[x]] += (1-frac[x])*paired_mass[x]
        assert 2*max(rem.values()) <= sum(rem.values())
        total = sum(paired_mass)
        for c in cells:
            positive = [paired_mass[i] for i in by_cell[c]]
            negative = total-sum(positive)
            for t in caps:
                value = sum(min(w, t*t) for w in positive)-negative
                assert value <= cost*t*t
                br[c, t] += value
    assert budget_sum == B*B
    for (c, t), amount in a.items():
        assert amount**2 - b[c]**2 <= br[c, t] <= (B*t)**2
        assert amount-b[c] <= B*t
    return cuts, len(a), fractional


def list_check(n, rng):
    """Rescore every atom of a simultaneous dense mixture, including the entropy test."""
    sizes = n, n
    parts = blocks(sizes)
    N = 1 << (2*n)
    cells = [cell(x, parts) for x in range(N)]
    target = [Q([9, 3, 3, 1][c], 4*N) for c in cells]
    t = Q(9, 4*N)
    a = Q(9, 4)*binomial_mass(n)
    d = a*binomial_mass(n)
    laws = [weight_table(2*n, rng) for _ in range(4)] + [level_table(sizes), [1]*N]
    weights = [Q(1, 64), Q(1, 32), Q(1, 16), Q(1, 8), Q(1, 4), Q(33, 64)]
    assert sum(weights) == 1
    mixture = [Q(0)]*N
    overlap = signed = Q(0)
    for raw, w in zip(laws, weights):
        scale = w/sum(raw)
        q = [z*scale for z in raw]
        pos = sum(min(v, t) for v, c in zip(q, cells) if c == 0)
        neg = sum(v for v, c in zip(q, cells) if c == 3)
        other = sum(v for v, c in zip(q, cells) if c)
        assert pos-other <= d
        z = 2*(pos-neg)
        assert z <= min(2*w, w+d, 2*a) <= min(w, 2*a)+min(w, d)
        signed += z
        overlap += pos
        mixture = [s+v for s, v in zip(mixture, q)]
    tv = sum(abs(p-q) for p, q in zip(target, mixture))/2
    assert Q(9, 16)-tv <= overlap <= Q(7, 16)+tv+len(laws)*d
    assert 1-4*tv <= signed


def check_identities():
    for n in range(151):
        assert sum(comb(n, i)*central(i)*central(n-i) for i in range(0, n+1, 2)) == central(n)**2
        assert sum((-1)**k*comb(n, k)**2 for k in range(n+1)) == (
            0 if n % 2 else (-1)**(n//2)*central(n))
    eps = Q(1, 100)
    target = [Q(i, 16) for i in (9, 3, 3, 1)]
    hull = [Q(i, 14) for i in (7, 3, 3, 1)]
    moved = [a*(1-(Q(1, 8)-2*eps)) + (i == 0)*(Q(1, 8)-2*eps)
             for i, a in enumerate(hull)]
    assert sum(abs(p-q) for p, q in zip(target, moved))/2 == eps
    assert moved[0] == target[0]-eps
    for n in (101, 200, 1000):
        slackened = eps-Q(1, n)
        base = Q(1, 4)+4*slackened
        single = Q(1, 4)-2*slackened
        q = [base/4 + single*k/2 + Q(i == 0, 4) for i, k in enumerate((2, 1, 1, 0))]
        assert sum(q) == 1 and sum(abs(p-v) for p, v in zip(target, q))/2 == slackened


if __name__ == "__main__":
    check_identities()
    random = Random(20261226)
    totals = [0, 0, 0]
    for lengths in [(), (0,), (1,), (5,), (0, 3), (1, 1), (2, 3), (3, 3),
                    (3, 4), (4, 4), (2, 1, 3), (2, 2, 2), (0, 1, 0, 4)]:
        size = sum(lengths)
        for table in [level_table(lengths), [1]*(1 << size)] + [
                weight_table(size, random) for _ in range(3)]:
            totals = [x+y for x, y in zip(totals, paired(lengths, table))]
    assert totals[-1] > 0
    for length in range(1, 7):
        list_check(length, random)
    print("65 laws, cuts, cell-cap checks, fractional product atoms:", *totals)
    print("151 central-count identities, 6 mixture tests, cell and entropy weights passed")
