"""Exact controls for the remaining transfer claims. Run beside endpoint.py."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import factorial, prod

from endpoint import collect, fold, parity, prefix, score


def check(terms, goal, num, cut=None):
    for a, b in terms:
        assert len(a) == len(b) == num
        assert min(a) >= 0 and min(b) >= 0
    pairs = 0
    for x, y in product(range(num), repeat=2):
        if cut is None or (cut[x] and not cut[y]):
            assert sum(a[x]*b[y] for a, b in terms) == goal(x, y), (x, y, goal(x, y))
            pairs += 1
    assert pairs
    return pairs


def affine(n, masks, offset):
    # Multiplicities are input prices. Complemented copies have equal distances.
    m = len(masks)
    words = range(1 << n)
    num = len(words)
    bits = [[(x >> i) & 1 for i in range(n)] for x in words]
    vals = [offset ^ sum(parity(a, x) << j for j, a in enumerate(masks)) for x in words]
    rows = Counter(a for a in masks if a)
    signs = {a: tuple((1-2*((i+j) % 3 == 1))*((a >> i) & 1) for i in range(n))
             for j, a in enumerate(rows)}
    gram = [[sum(rows[a]*u[i]*u[j] for a, u in signs.items())
             for j in range(n)] for i in range(n)]
    T = max(1, max(sum(map(abs, row)) for row in gram))
    rem = [[T*(i == j)-gram[i][j] for j in range(n)] for i in range(n)]
    terms = []
    collect(terms, rem, bits)
    for a, row in signs.items():
        score(terms, row, bits, rows[a], True)
    assert len(terms) == 4*n + 2*sum((a.bit_count()-1).bit_length() for a in rows)

    def H(x, y):
        return (x ^ y).bit_count()

    check(terms, lambda x, y: T*H(x, y) - H(vals[x], vals[y]), num)
    # Recompute the separate high-to-low digit costs.
    tariffs = [0]*n
    for a, w in rows.items():
        k = a.bit_count()
        h = k.bit_length()
        lam = [w]
        for b in range(1, h):
            lam.append((1 << b)*sum(lam))
        assert sum(lam) == w*prod(1+(1 << b) for b in range(1, h))
        for i in range(n):
            if (a >> i) & 1:
                tariffs[i] += sum(lam)
        for x in words:
            rest = (a & x).bit_count()
            for b in reversed(range(h)):
                u = int(rest >= (1 << b))
                rest -= u << b
            assert u == parity(a, x)
    assert T <= max([1] + tariffs)

    # An output parity predicate selected on two positions. Its cube product
    # is used at unit shift, including on repeated rows of a proper image.
    chosen = 3
    cut = [parity(chosen, v) for v in vals]
    recv = []
    prefix(recv, chosen, m, range(1 << m), 1)
    pull = [([a[v] for v in vals], [b[v] for v in vals]) for a, b in recv]
    pairs = check(terms+pull, lambda x, y: T*H(x, y)-1, num, cut)

    # A threshold of signed parities. Choose a gap attained on the image.
    w = [1 + j % 3 for j in range(m)]
    z = [[((v >> j) & 1) ^ (j % 2) for j in range(m)] for v in vals]
    sums = [sum(a*b for a, b in zip(w, v)) for v in z]
    levels = sorted(set(sums))
    assert len(levels) > 1
    mid = len(levels)//2
    lo, hi = levels[mid-1], levels[mid]
    cut = [v >= hi for v in sums]
    aux = [([max(0, v-hi) for v in sums], [1]*num),
           ([1]*num, [max(0, lo-v) for v in sums])]
    for j in range(m):
        aux.append(([2*w[j]*(1-v[j]) for v in z], [v[j] for v in z]))
    check(aux, lambda x, y: sum(w[j]*(z[x][j] ^ z[y][j]) for j in range(m)) - hi + lo,
          num, cut)
    # Combine the two products without paying input disagreements twice.
    g = [[sum(w[j]*signs[a][i]*signs[a][h] for j, a in enumerate(masks) if a)
          for h in range(n)] for i in range(n)]
    tw = max(1, max(sum(map(abs, row)) for row in g))
    q = [[tw*(i == h)-g[i][h] for h in range(n)] for i in range(n)]
    full = []
    collect(full, q, bits)
    for a in rows:
        score(full, signs[a], bits, sum(v for b, v in zip(masks, w) if b == a), True)
    check(full+aux, lambda x, y: tw*H(x, y)-(hi-lo), num, cut)
    print(f"affine N={n}, m={m}, image={len(set(vals))}, T={T}, digit T={max(tariffs)}, "
          f"square terms={len(terms)}, cut pairs={pairs}, threshold gap={hi-lo}")


def mixed(n, gates, charges):
    words = range(1 << n)
    num = len(words)
    traces = [[(x >> i) & 1 for x in words] for i in range(n)]
    raw = list(traces)
    for kind, coef, bias in gates:
        values = [sum(a*traces[i][x] for i, a in coef.items()) for x in words]
        raw.append(values)
        if kind == 'P':
            assert all(abs(a) == 1 for a in coef.values())
            traces.append([(z+bias) % 2 for z in values])
        else:
            traces.append([int(z >= bias) for z in values])
        assert set(traces[-1]) == {0, 1}
    nodes = range(len(traces))
    demand = list(map(Fraction, charges))
    assert len(demand) == len(nodes)
    back = [[0]*num for _ in nodes]
    terms = []
    forward = [None]*len(nodes)
    for g in range(len(nodes)-1, n-1, -1):
        kind, coef, _ = gates[g-n]
        k = len(coef)
        if kind == 'P':
            weight = demand[g]
            forward[g] = [weight*z for z in traces[g]]
            vals = [v-min(raw[g]) for v in raw[g]]
            fold(terms, vals, k, weight, True)
            target, mult = raw[g], k
        else:
            upper = min(v for v, z in zip(raw[g], traces[g]) if z)
            lower = max(v for v, z in zip(raw[g], traces[g]) if not z)
            weight = demand[g]/(upper-lower)
            forward[g] = [weight*z for z in raw[g]]
            target, mult = traces[g], 1
        for i, a in coef.items():
            demand[i] += weight * mult * abs(a)
            for x in words:
                back[i][x] += weight*a*target[x]
    T = max([1] + demand[:n])
    for i in nodes:
        if i < n:
            forward[i] = [T*z for z in traces[i]]
        values = [a-b for a, b in zip(forward[i], back[i])]
        c = max(v for v, z in zip(values, traces[i]) if not z)
        s = [v-c-charges[i] if z else c-v for v, z in zip(values, traces[i])]
        assert min(s) >= 0
        for state in (0, 1):
            left = [t*(z == state) for t, z in zip(s, traces[i])]
            right = [int(z != state) for z in traces[i]]
            terms.extend([(left, right), (right, left)])
    assert len(terms) <= 4*len(nodes)+2*sum((len(a)-1).bit_length()
                                          for kind, a, _ in gates if kind == 'P')
    pairs = check(terms, lambda x, y: T*(x ^ y).bit_count()
                  - sum(w*(z[x] ^ z[y]) for w, z in zip(charges, traces)), num)
    print(f"circuit gates={len(gates)}, terms={len(terms)}, T={T}, pairs={pairs}")
    return T


def counts(m):
    def s(x):
        return x.bit_count()
    words = range(1 << m)
    gates = [('T', dict.fromkeys(range(m), 1), t) for t in range(1, m+1)]
    assert mixed(m, gates, [0]*m+[1]*m) == m
    # At unit shift the same subset test recovers the permutation.
    patterns = set()
    for perm in permutations(range(m)):
        pref = [0]
        for i in perm:
            pref.append(pref[-1] | 1 << i)
        zero = set()
        for x in words:
            total = sum(s(x ^ y) - abs(s(x)-s(y)) for y in pref)
            slack = sum(i+1 for i, b in enumerate(perm) if (x >> b) & 1) - s(x)*(s(x)+1)//2
            assert total == 2*slack
            if not total:
                zero.add(x)
        assert zero == set(pref)
        patterns.add(frozenset(zero))
    assert len(patterns) == factorial(m)
    print(f"unit count m={m}, distinct patterns={len(patterns)}")


def letters():
    q = (2, 4, 4)
    N = 4
    L = len(q)
    words = list(product(*(range(a) for a in q)))
    D = sum(q)
    proj = ((1, 2, 3), (1, 1, 2), (0, 3, 0), (0, 0, 0))
    s = [[sum(parity(a, x) for a, x in zip(row, z)) for row in proj] for z in words]
    terms = []
    for i in range(L):
        for v in range(q[i]):
            left = [N*L*(z[i] != v) - sum((parity(row[i], z[i])-parity(row[i], v))
                    * (2*t-L) for row, t in zip(proj, u)) for z, u in zip(words, s)]
            right = [int(z[i] == v) for z in words]
            terms.extend([(left, right), (right, left)])
    for j in range(N):
        fold(terms, [u[j] for u in s], L, 2, True)
    assert len(terms) == 2*D + 2*N*(L-1).bit_length()
    pairs = check(terms, lambda x, y: 2*(N*L*sum(a != b for a, b in zip(words[x], words[y]))
                  - sum((a-b) % 2 for a, b in zip(s[x], s[y]))), len(words))
    print(f"letters D={D}, N={N}, terms={len(terms)}, pairs={pairs}")


if __name__ == "__main__":
    affine(5, [7, 11, 13, 19, 26], 5)
    affine(5, [31, 16, 31, 15, 0, 15], 23)
    affine(5, [1, 3, 7, 15, 31], 12)
    mixed(5, [('P', {0: 1, 1: -1, 2: 1}, 1),
              ('T', {0: 2, 1: -4, 3: 4, 5: 2}, 3),
              ('P', {0: -1, 4: 1, 5: 1, 6: -1}, 0),
              ('T', {0: 3, 5: -3, 6: -2, 7: 2}, 1)],
          [1, 0, 0, 0, 0, 2, 1, 3, 1])
    counts(5)
    letters()
