"""Exhaustive lifted records, mixed index and forbidden map corrections."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import log2


def entropy(records, *indices):
    m = defaultdict(F)
    for key, w in records.items():
        m[tuple(key[i] for i in indices)] += w
    return -sum(float(v)*log2(v) for v in m.values() if v)


def check(n):
    # X binary, Y noisy copy, three reports, no report equals X.
    # A coin is shared and one bit sent. Decoder uses both and global parity.
    full = defaultdict(F)
    pair = defaultdict(F)
    for x, y, seed, bit in product(product(range(2), repeat=n),
                                    product(range(2), repeat=n), range(2), range(2)):
        distance = sum(a != b for a, b in zip(x, y))
        m = (sum(x)+seed+bit) % 2
        z = tuple((b+m+seed+sum(y)+i) % 3 for i, b in enumerate(y))
        prob = F(2**(n-distance), 2**(n+1)*3**n)*F(3 if not bit else 1, 4)
        full[x, y, (seed, m), z] += prob
        pair[x, z] += prob
    assert sum(full.values()) == 1
    lift = {}
    for key, w in full.items():
        x, y, j, z = key
        if all(a != b for a, b in zip(x, z)):
            lift[key] = w*min(1, F(1, 4**n)/pair[x, z])
    total = sum(lift.values())
    tilted = {key: w/total for key, w in lift.items()}
    mixed = defaultdict(F)
    for (x, y, j, z), w in tilted.items():
        for i in range(n):
            mixed[x[i], y[i], (i, j, x[:i], y[i+1:]), z[i]] += w/n
    assert sum(mixed.values()) == 1
    def h(*indices):
        return entropy(mixed, *indices)
    def H(*indices):
        return entropy(tilted, *indices)
    cross = sum(float(w)*log2(3 if x == y else 6)
                for (x, y, u, z), w in mixed.items())
    one = cross-h(0)+h(0, 2)-h(1, 2)-h(0, 1, 2, 3)+h(1, 2, 3)
    block = cross+(-H(0)+H(0, 2)-H(1, 2)-H(0, 1, 2, 3)+H(1, 2, 3))/n
    assert abs((H(0, 2)-H(1, 2))/n-h(0, 2)+h(1, 2)) < 1e-10
    k = -log2(total)/n
    info = h(0, 1)-h(1)-h(0, 1, 2)+h(1, 2)
    assert -1e-10 <= one <= block+1e-10 <= k+2e-10
    assert info <= 1/n+k+1e-10 and 2-h(0, 3) <= k+1e-10
    return len(tilted), total, one, k


def parity(n):
    # Conditioning on an even observation word costs exactly one bit.
    words = [y for y in product(range(2), repeat=n) if sum(y) % 2 == 0]
    def leakage(context):
        law = defaultdict(F)
        for y in words:
            for i in range(n):
                law[i, y[i], context(y, i)] += F(1, n*len(words))
        return 1-entropy(law, 0, 1, 2)+entropy(law, 0, 2)
    assert abs(leakage(lambda y, i: y[:i]+y[i+1:])-1) < 1e-10
    assert abs(leakage(lambda y, i: y[i+1:])-1/n) < 1e-10


def repair():
    # Each f has two observation cells. Only two outputs are allowed.
    count = 0
    maps = list(product(range(3), repeat=2))
    for i, j, u, v in product(range(1, 10), range(1, 10), maps, maps):
        a = [F(i, 10), 1-F(i, 10)]
        b = [F(j, 10), 1-F(j, 10), F(0)]
        probs = [(u, F(1, 4)), (v, F(3, 4))]
        def row(items):
            return [sum(w*a[y] for f, w in items for y in (0, 1) if f[y] == z)
                    for z in range(3)]
        bad = sum(w for f, w in probs if 2 in f)
        assert bad*min(a) <= row(probs)[2]
        d = row([((0, 0) if 2 in f else f, w) for f, w in probs])
        lam = min(1, max(abs(x-y) for x, y in zip(d, b))/min(b[:2]))
        extra = [y-(1-lam)*x for x, y in zip(d, b)]
        assert min(extra) >= 0 and sum(extra) == lam
        count += 1
    return count


if __name__ == "__main__":
    for n in range(2, 7):
        parity(n)
        print("n, retained records, overlap, defect, budget:", n, *check(n))
    print("Exact map repairs:", repair())
