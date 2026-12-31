"""Small integer and rational tests for the rectangular sign transfers."""
from fractions import Fraction as F
from itertools import combinations, permutations, product


def rank(rows):
    """Exact row rank by fraction-free elimination with no recovery choices."""
    pivots = {}
    for row in rows:
        v = tuple(row)
        for i in range(len(v)):
            if v[i] == 0:
                continue
            if i not in pivots:
                pivots[i] = v
                break
            w = pivots[i]
            v = tuple(w[i]*a - v[i]*b for a, b in zip(v, w))
    return len(pivots)


def orbit():
    # A 2-space with two columns, padded by a zero column. Act on all 3 rows.
    base = [(1, 2, 0, 0, -1, 0, 1, 1, 0), (2, 0, 0, 3, 4, 0, 0, -1, 0)]
    mixed = [tuple(a + 3*b for a, b in zip(*base)),
             tuple(5*a - 2*b for a, b in zip(*base))]
    assert rank(base + mixed) == rank(base) == rank(mixed) == 2
    moves = list(product(permutations(range(3)), product((-1, 1), repeat=3)))
    copies = []
    for (p, s), (q, t) in product(moves, repeat=2):
        def act(v):
            return tuple(s[i]*t[j]*v[3*p[i]+q[j]]
                         for i, j in product(range(3), repeat=2))
        E = list(map(act, base))
        assert rank(E + list(map(act, mixed))) == 2
        copies.append(E)
    W = []
    gains = []
    for _ in range(5):
        w = rank(W)
        increments = [rank(W + E) - w for E in copies]
        assert 9 * sum(2 - g for g in increments) <= len(copies) * 2 * w
        pick = increments.index(max(increments))
        W += copies[pick]
        gains.append(increments[pick])
    assert 2*rank(W) >= 9
    return len(copies), gains


def rows():
    # Pivot spaces on the first two rows have disjoint output supports.
    H = [[(1, 0, 0, 0), (0, 1, 0, 0)], [(0, 0, 1, 0), (0, 0, 0, 1)]]
    assert not any(all(rank([[v[i] for i in pair] for v in B]) == 2 for B in H)
                   for pair in combinations(range(4), 2))

    def project(v):
        return (v[0]+v[2], v[1]+v[2]+v[3])

    assert all(rank(map(project, B)) == 2 for B in H)
    trials = failures = 0
    for j in range(4):
        a, b, c, d = (int(i == j) for i in range(4))
        U = [(a, b, 0, 0), (b, a, c-b, d-a-c+b), (a+c, b+d, a, d), (c, a, d, b)]
        assert list(map(project, U[:2])) == [(a, b), (c, d)]
        for x, y, r, s in product((-1, 1), repeat=4):
            def read(z):
                return project([sum(v*w for v, w in zip(z, col)) for col in zip(*U)])
            first, second = read((x, y, r, s)), read((-x, -y, r, s))
            target = (x*a + y*c, x*b + y*d)
            assert tuple(p-q for p, q in zip(first, second)) == tuple(2*w for w in target)
            failures += first != target
            trials += 1
    assert failures
    return trials, failures


def digits(K, k):
    # A charged majority coming from a cost function on the whole cube.
    def cost(x):
        return 64 if len({v % 2 for v in x}) == 1 else 1

    words = list(product(range(K), repeat=k))
    M = F(sum(map(cost, words)), len(words))
    cheap = {x for x in words if cost(x) <= 2*M}
    assert 2*len(cheap) > len(words)
    high = tuple(i % (K//2) for i in range(k))
    pairs = {}
    total = 0
    h = (k+1)//2
    for bits in product((0, 1), repeat=k):
        a = tuple(2*t+x for t, x in zip(high, bits))
        b = tuple(2*t+1-x for t, x in zip(high, bits))
        charge = cost(a) + cost(b)
        total += charge
        if charge <= 4*M:
            pairs[bits[:h]] = (a, b)
    assert total <= 2*M*2**k and len(pairs) == 2**h
    tested = wraps = 0
    targets = set()
    for x, y in product(cheap, repeat=2):
        z = tuple((a-b) % K for a, b in zip(x, y))
        w = tuple(int(a < b) for a, b in zip(x, y))
        P, Q = pairs[w[:h]], pairs[(1,)*h]
        assert sum(map(cost, (x, y, *P, *Q))) <= 12*M
        for i in range(h):
            def center(u):
                return 2*u[i] - (K-1)
            correction = K * sum(center(a)-center(b) for a, b in (P, Q))
            assert 4*z[i] == 2*(center(x)-center(y)) + correction
        targets.add(z)
        wraps += any(w[:h])
        tested += 1
    assert len(targets) == K**k and wraps
    return K, len(targets), tested, wraps


def dense_change(m, j, h):
    # The block decoder changes by I+J with J the all-ones matrix.
    # Original measurements are block signed sums. Check all data units.
    blocks = [range(i, min(i+h, m)) for i in range(0, m, h)]
    bank = [(b, signs, a) for b in blocks for signs in product((-1, 1), repeat=len(b))
            for a in range(j)]
    L = len(bank)
    for x in product((-1, 1), repeat=m):
        use = tuple((i, a) for i, (b, v, a) in enumerate(bank)
                        if tuple(x[t] for t in b) == v)
        assert len(use) == j*len(blocks)
        for r, c in product(range(m), range(j)):
            D = [v[b.index(r)] if a == c and r in b else 0 for b, v, a in bank]
            # Invert the basis change on the measurements, clearing L+1.
            shift = sum(D)
            scaled = [(L+1)*v-shift for v in D]
            for a in range(j):
                # Every new coefficient is at least the number of blocks.
                val = len(blocks)*sum(scaled) + sum(scaled[i] for i, e in use if e == a)
                assert val == (L+1)*x[r]*int(c == a)
    return m, j, h, j*len(blocks), L


def roundings():
    for q in range(1, 5001):
        k = (2*q+6)//7
        h = (k+1)//2
        assert 49*(k-1)*(2*q-k+1) < 24*q*q
        assert 7*h >= q
        for n in (128*q, 128*q+1, 129*q-1):
            tiles = ((n+h-1)//h)**2
            for d in (1, q, q*q//2+1, q*q):
                p = (q*q+d-1)//d
                assert tiles*p*d <= 128*n*n
    return 5000


if __name__ == "__main__":
    print("signed copies, gains", orbit())
    print("row trials, uncorrected failures", rows())
    for K in (2, 4):
        print("alphabet, targets, pairs, wraps", digits(K, 4))
    for shape in [(4, 4, 2), (6, 2, 3), (3, 5, 2)]:
        print("rows, outputs, width, block activity, mixed activity", dense_change(*shape))
    print("rounding sides", roundings())
