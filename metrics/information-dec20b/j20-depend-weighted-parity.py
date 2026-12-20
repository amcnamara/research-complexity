"""Checks for weighted four-bit parity, using only the standard library."""

from collections import Counter
from itertools import combinations, product
from math import log2, prod
from random import Random


def allocation():
    # Both the exact finite-difference bound and the weaker tilted bound.
    matched = [[2*i+((z >> i) & 1) for i in range(4)] for z in range(16)]
    checks = equal = 0
    for weights in product(range(4), repeat=8):
        total = sum(weights)
        if not total:
            continue
        terms = [1, 1]
        for z, row in enumerate(matched):
            s = sum(weights[i] for i in row)
            terms[z.bit_count() % 2] *= s**s
        illegal, legal = terms
        assert illegal * 27**total <= legal * 32**total
        assert illegal**4 < 2**total * legal**4
        checks += 1
        equal += int(illegal * 27**total == legal * 32**total)
    return checks, equal


def covers():
    # Letters ordered by antipodal pair, one-bit member first.
    pairs = [tuple((2*i, 2*i+1)) for i in range(4)]
    stars = [x for x in product(*pairs) if sum(x) % 2 == 0]
    pins = [x for x in product(*pairs) if sum(x) % 2 == 1]
    even = list(range(8))
    feasible = 0
    for w in product(range(4), repeat=8):
        b = min(sum(w[i] for i in row) for row in pairs + stars)
        best = max(sum(w[i] for i in f) for f in stars +
                   [tuple(i for i in even if i not in pair) for pair in pairs])
        assert b == sum(w)-best
        if not b:
            continue
        # Greedily reduce integral weights to a minimal cover of level b.
        z = list(w)
        for i in even:
            z[i] -= min([z[i]]+[sum(z[j] for j in row)-b
                                 for row in pairs+stars if i in row])
        assert all(z[i]+z[j] == b for i, j in pairs)
        assert all(sum(z[j] for j in row) >= b for row in stars)
        if b == 1:
            assert tuple(i for i, a in enumerate(z) if a) in pins
        feasible += 1
    return feasible


def entropy(values):
    return -sum(p*log2(p) for p in values if p)


def normalize(values):
    z = sum(values)
    return [v/z for v in values]


def kl(p, q):
    return sum(v*log2(v/w) for v, w in zip(p, q) if v)


def check_pair(r, q, n, beta):
    base = list(range(8**n))
    legal = [x for x in base if all(((x >> (3*i)) & 7).bit_count() % 2 == 0
                                    for i in range(n))]
    assert set(x for x in base if r[x]) <= set(legal)
    h = e = charge = 0.
    count = 0
    for s in legal:
        changed = [i for i in range(n) if s & (7 << (3*i))]
        shared = sum((7 << (3*i)) & ~s for i in changed)
        mask = [r[x]*r[x ^ s] for x in base]
        mass = sum(mask)
        if not mass:
            continue
        truth = normalize(mask)
        prop = normalize([q[x]*q[x ^ s] for x in base])
        ds = kl(truth, prop)
        # B records all changed pairs. J is its pair parity and the
        # agreeing-bit pattern, so e_s = d - H(B) + H(J).
        jlaw, blaw = Counter(), Counter()
        for x in legal:
            jlaw[x & shared] += truth[x]
            blaw[x & s] += truth[x]
        hs = entropy(jlaw.values())
        es = len(changed)-entropy(blaw.values())+hs
        ell = sum(a*b*(j ^ k).bit_count()
                  for j, a in jlaw.items() for k, b in jlaw.items())
        assert hs <= ds+2*beta*ell+1e-9
        assert (1-4*beta)*ell <= 2*es+2*ds+1e-9
        count += 1
        h += mass*hs
        e += mass*es
        charge += mass*ds
    div = kl(r, q)
    gap = entropy(r)-n*log2(3)
    assert charge <= 2*div+1e-9
    assert 5*gap/3 <= h-e/3+1e-9
    assert h <= e/3+8*div/3+1e-9
    assert gap <= 8*div/5+1e-9
    return count


def tilted():
    rng = Random(125980)
    laws = masks = 0
    for n in range(1, 4):
        base = list(range(8**n))
        features = [1 << i for i in range(3*n)]
        features += [i | j for i, j in combinations(features, 2)]
        weights = [[((x >> (3*i)) & 7).bit_count() for i in range(n)] for x in base]
        bad = [sum(a % 2 for a in w) for w in weights]
        for k in range(48):
            beta = [0., log2(32/27)/4, 1/16][k % 3]
            fields = [rng.uniform(-1, 1) for _ in features]
            penalty = [0, 1, 8, 22][k % 4]
            energy = [sum(c for t, c in zip(features, fields) if x & t == t)
                      - penalty * sum((a-2)**2 for a in weights[x]) for x in base]
            if k in (0, 1, 2):
                energy = [-22 * sum((a-2)**2 for a in w) for w in weights]
            q = normalize([2.**(a-beta*b) for a, b in zip(energy, bad)])
            if k % 5 == 3:
                r = normalize([rng.randrange(10) if not b else 0 for b in bad])
            else:
                r = normalize([v if not b else 0 for v, b in zip(q, bad)])
            masks += check_pair(r, q, n, beta)
            laws += 1
    return laws, masks


def scalar():
    count = 0
    for i in range(100, 301):
        x = i/300
        for j in range(101):
            y = j/300
            rhs = x*log2(2*x/(x+y))
            if y:
                rhs += y*log2(2*y/(x+y))
            assert (1/3-y)*x*log2(3*x) <= 2*rhs/3+1e-14
            count += 1
    return count


if __name__ == "__main__":
    print("dual multiplier arrays, sharp equalities", allocation())
    print("positive cover levels", covers())
    print("tilted laws, positive masks", tilted())
    print("crossing points", scalar())
