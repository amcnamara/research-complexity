"""Exact finite controls for mixtures-jan01. Run with Python 3, no packages."""
from itertools import combinations_with_replacement, product, permutations
from fractions import Fraction as F


def packed(groups, m, B):
    code = 0
    for x in groups:
        left = right = area = 0
        order = sorted((v, j) for j, v in enumerate(x))
        for i in reversed(range(m)):
            v, j = order[i]
            a, b = B**(m*j), B**j
            left += a
            area += a*right + b*left
            right += b
            code += (v - (order[i-1][0] if i else 0))*area
    for j, l in product(range(m), repeat=2):
        assert code//B**(m*j+l) % B == sum(min(x[j], x[l]) for x in groups)


def recognize(v, W, M, a):
    r = range(len(v))
    nbr = [{j for j in r if W[i][j] < min(v[i], v[j])} for i in r]
    live = {i for i in r if nbr[i]}
    if not live:
        return 0
    root = min(live)
    odd = nbr[root]
    even = set().union(*(nbr[i] for i in odd))
    odd = set().union(*(nbr[i] for i in even))
    assert even.isdisjoint(odd) and even | odd == live
    top = max(v[i] for i in live)
    for high in (even, odd):
        atom = [int(i in high if i in live else v[i] >= top) for i in r]
        x = [v[i]-a*atom[i] for i in r]
        if all(0 <= u <= M-a for u in x) and all(
                W[i][j] == min(x[i], x[j])+a*atom[i]*atom[j]
                for i, j in product(r, repeat=2)):
            return 1
    raise AssertionError((v, W, M, a))


def test_graph():
    total = crossed = 0
    for m in range(1, 6):
        for x in combinations_with_replacement(range(6), m):
            for a, atom in product(range(6), product(range(2), repeat=m)):
                # Relabel to alternate pivot order and isolate high and low items.
                order = list(range(m))[::-1] if a % 2 else list(range(m))
                v = [x[i]+a*atom[i] for i in order]
                W = [[min(x[i], x[j])+a*atom[i]*atom[j] for j in order] for i in order]
                crossed += recognize(v, W, 5+a, a)
                total += 1
    print("atom tests, crossing cases", total, crossed)


def digits(v, bits):
    n = 0
    for i in reversed(range(bits)):
        b = min(1, max(0, 8*(v-2**i)+1))
        if b not in (0, 1):
            return None
        n += int(b)*2**i
        v -= b*2**i
    return n


def test_split():
    entries = rows = bad = 0
    for H in (2, 6, 15):
        for ratio in sorted({F(i, d) for d in range(1, 19) for i in range(2*H*d+1)}):
            bits = (3*H+2).bit_length()
            count = 0
            for shift in (F(1, 4), F(3, 4)):
                n = digits(ratio+shift, bits)
                if n is None:
                    bad += 1
                    continue
                count += 1
                d = ratio-n
                assert abs(d) <= F(3, 4)
                for x, b in product(range(H+1), (0, 1)):
                    y = x+ratio*b
                    C = digits(y+(1-d)/2, bits)
                    assert C == x+n*b
                    other = C + (1 if d >= 0 else -1)*b
                    assert other >= 0 and (1-abs(d))*C+abs(d)*other == y
                    entries += 1
            assert count > 0
            rows += 1
    print("ratios, rejected offsets, split entries", rows, bad, entries)


def test_defects():
    trials = 0
    for r in (3, 4):
        from itertools import combinations
        k = 3*r
        pairs = [(i, i+1) for i in range(r, k-2, 2)]
        for A in combinations(range(k), r):
            a = [int(l in A) for l in range(k)]
            w = [max([abs((a[u]+a[v]-1)*a[l]) for u, v in pairs] +
                     [a[s]*a[l] for s in (k-1, k-2)]) for l in range(k)]
            good = sum(a[:r]) == 1 and sum(a[-2:]) == 0 and all(
                a[u]+a[v] == 1 for u, v in pairs)
            assert w == ([0]*k if good else a)
            trials += 1
    print("mask tests", trials)


def test_orders():
    t = 3
    sig = set()
    for A in product(permutations(range(1,t+1)), repeat=4):
        words = []
        for a, l in product(range(t), range(1,t)):
            chosen = [int(x[a] <= l) for x in A]
            for i, e in product(range(4), range(1,t)):
                assert chosen[i]+int(e>l)+int(e<A[i][a]) in (1,2)
                if not chosen[i]:
                    assert int(l < A[i][a]) == 1
            words += chosen
        sig.add(tuple(words))
    assert len(sig) == 6**4
    print("order signatures", len(sig))


if __name__ == "__main__":
    for v in product(range(4), repeat=5):
        packed([v, v[1:]+v[:1], v[::-1]], 5, 16)
    print("packed arrays", 4**5)
    test_graph()
    test_split()
    test_defects()
    test_orders()
