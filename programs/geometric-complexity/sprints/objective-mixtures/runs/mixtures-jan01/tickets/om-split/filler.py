"""Exact main-mask comparisons with zero, one and many filler hits."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
from intervals import rank, loss


def padding():
    checks = 0
    for r in (6, 8, 10):
        k = r//2 - 1
        full = set(range(k))
        # Fixed positive weights with second moment <= 1 including equality.
        for delta in (0, 1, 7):
            weights = [(set(s), 1) for l in range(1, k+1)
                       for s in combinations(full, l)]
            weights.append((set(), delta + sum(len(s)**2-1 for s, _ in weights)))
            # No normalization needed for equality after multiplying by total mass.
            for q in range(r+1):
                masks = []
                for s, weight in weights:
                    pads = list(combinations(range(r), r-1-len(s)))
                    hit = [sum(i < q for i in pad) for pad in pads]
                    avg = F(sum(hit), len(hit))
                    assert avg == q*F(r-1-len(s), r)
                    masks.append((s, weight, avg, hit))
                for x, word in product((0, 1), product((0, 1), repeat=k)):
                    cost = predicted = base = 0
                    for s, weight, avg, hit in masks:
                        j = sum(word[i] for i in s)
                        cost += weight*F(sum(loss(w+x+j) for w in hit), len(hit))
                        if q <= 1:
                            base += weight*(1-avg)*(1-len(s))
                            predicted += weight*((1-avg)*(1-x)*sum(1-word[i] for i in s)
                                                 + avg*x*j + comb(j, 2))
                        else:
                            t = F(r-1-len(s), r)
                            assert (q-2)*t >= 0 and 2*t-1 >= 0
                            predicted += weight*(F(sum(map(loss, hit)), len(hit))
                                                 + ((q-2)*t+2*t-1)*(x+j)+comb(x+j, 2))
                    assert base >= 0 and cost == predicted + (1-x)*base
                    checks += 1
    print("Uniform filler comparisons", checks)


def changes():
    # Six markers. Restrict to two distinct indices on each side of
    # the comparison, for 12 visible nodes and three coefficients.
    m, d = 6, 3
    sets = list(map(frozenset, combinations(range(m), m//2)))
    nodes = {(i, j): m*i+j+1 for i, j in product(range(m), repeat=2)}
    scale = 2*(m*m)**(m*m//2+d)
    ranks = flips = 0
    for g, h in product(sets, repeat=2):
        if len(h-g) != 2:
            continue
        block = [a for a in nodes if a[0] in h-g]
        def value(bits, e, a):
            t = nodes[a]
            z = 0
            if e is not None and len(bits) == m//2:
                z = F(t**e * prod(t-x for b, x in nodes.items() if b[0] in bits), scale)
            assert abs(z) < 1 and (a[0] not in bits or z == 0)
            return [int(a[0] not in bits)+z, int(a[0] not in bits)-z]
        def row(bits, e):
            return [v for a in block for v in value(bits, e, a)]
        ref = row(g, None)
        diffs = []
        for i in h-g:
            change = [a-b for a, b in zip(ref, row(g | {i}, None))]
            assert min(change) == 0 and sum(change) == 2*m
            diffs.append(change)
            flips += 1
        code = [[a-b for a, b in zip(row(g, e), ref)] for e in range(d)]
        assert rank(diffs + code) == d + len(h-g)
        for j in range(len(block)):
            take = [(2*j+k) % (2*len(block)) for k in range(d)]
            # Read one chosen sign per distinct node.
            take = [(q + k) % (2*len(block)) for k, q in enumerate(take)]
            assert rank([[r[i] for i in take] for r in code]) == d
            ranks += 1
    print("Marker flips and independent restrictions", flips, ranks)


if __name__ == "__main__":
    padding()
    changes()
