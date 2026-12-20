"""Run python3.13 -B metrics/information-dec20b/j20-mix-fluctuation.py."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, log, sqrt, tanh

N = 4
WORDS = range(1 << N)
SPINS = [tuple(2*((x >> i) & 1)-1 for i in range(N)) for x in WORDS]


def normalize(weights):
    total = sum(weights)
    return tuple(w/total for w in weights)


def entropy(q):
    return -sum(float(p)*log(p) for p in q if p)


def verify_product(q, groups):
    """Independence over all terminal groups, with null sections allowed."""
    margins = []
    for g in set(groups):
        mask = sum(1 << i for i in range(N) if groups[i] == g)
        marginal = defaultdict(F)
        for x, p in enumerate(q):
            marginal[x & mask] += p
        margins.append((mask, marginal))
    for x, p in enumerate(q):
        factor = F(1)
        for mask, marginal in margins:
            factor *= marginal[x & mask]
        assert p == factor


def tree(q, depth):
    """One label. Preserve the first word, refresh the other conditionally."""
    root = q
    d0 = N*log(2)-entropy(q)
    counts = Counter()
    d = [0.]*(depth+1)
    loss = [0.]*depth
    recovered = [F(0)]*len(root)
    crossings = defaultdict(F)

    def visit(level, weight, groups, law):
        counts[level] += 1
        verify_product(law, groups)
        d[level] += float(weight)*(N*log(2)-entropy(law))
        if level == depth:
            for x, p in enumerate(law):
                recovered[x] += weight*p
            crossings[(groups[0] != groups[1]) + (groups[2] != groups[3])] += weight
            return
        masks = []
        for z in WORDS:
            joint = [law[x]*law[x ^ z] for x in WORDS]
            mass = sum(joint)
            masks.append(mass)
            if mass:
                next_groups = tuple(2*g+((z >> i) & 1) for i, g in enumerate(groups))
                visit(level+1, weight*mass, next_groups, normalize(joint))
        loss[level] += float(weight)*(N*log(2)-entropy(masks))
    visit(0, F(1), (0,)*N, root)
    assert tuple(recovered) == root and sum(crossings.values()) == 1
    for i in range(depth):
        assert abs(2*d[i]-d[i+1]-loss[i]) < 1e-9
    assert d[-1]+sum(loss) <= 2**depth*d0+1e-9
    return sum(counts.values()), crossings


def adverse():
    def energy(word):
        return sum(a*b*(1 if (i+j) % 3 else -1)
                   for i, a in enumerate(word) for j, b in enumerate(word[:i]))+word[1]-word[2]
    weights = [F(2)**energy(x) for x in SPINS]
    dense = normalize(weights)
    hard = normalize([w*int(sum(s)==0) for w, s in zip(weights, SPINS)])
    count, crossings = tree(normalize([F(1)]*16), 3)
    assert crossings == {0: F(1, 64), 1: F(14, 64), 2: F(49, 64)}
    print('nodes', count, tree(dense, 3)[0], tree(hard, 3)[0])
    # A second draw from the original law can reintroduce a crossing edge.
    z = 1
    child = normalize([dense[x]*dense[x ^ z] for x in WORDS])
    wrong = normalize([child[x]*dense[x] for x in WORDS])
    assert wrong[0]*wrong[3] != wrong[1]*wrong[2]


def profile():
    # Under the uniform word the x signs and xy signs are exactly independent.
    for n in (4, 16, 64, 256):
        row = [(comb(n, i)/2**n, tanh((2*i-n)/sqrt(n))) for i in range(n+1)]
        mixed = 0.
        for p, a in row:
            assert abs(sum(q*(1+a*z/2) for q, z in row)-1) < 1e-12
            for q, z in row:
                mixed += p*q*a*z*(1+a*z/2)
        assert mixed > .07
        print(n, 'mixed moment', mixed)


if __name__ == '__main__':
    adverse()
    profile()
