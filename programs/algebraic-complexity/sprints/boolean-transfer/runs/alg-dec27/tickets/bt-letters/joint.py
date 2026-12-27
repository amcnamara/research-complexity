"""Replay the joint letter product on complete input squares.

Finite lists here can be shorter than the sufficient existence bounds.
For each example the coverage, spectral and rounding certificates are
checked exactly. Decimal square roots only propose the integer matrix.
"""

from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import product
from random import Random

from products import check, fold, image, parity, prefix


def project(pair, letter):
    a, b = pair
    return parity(a & letter) | (parity(b & letter) << 1)


def bank(d, count, rng):
    """Two-bit projections with certified coverage on the entire alphabet."""
    assert count > 0 and not (count & (count-1))
    q = 1 << d
    if d <= 2:
        pairs = [(1 % q, 2 % q)]*count
    else:
        # For these small test alphabets use a full linear family.
        # The second row is a shift with one feedback bit. The checks
        # below establish coverage directly, without assumptions on it.
        assert count % q == 0
        pairs = [(a, ((a << 1) % q) ^ (3 if 2*a >= q else 0)) for a in range(q)]
        pairs *= count//q
        rng.shuffle(pairs)
    assert len(pairs) == count
    for z in range(1, q):
        assert 3*sum(bool(project(p, z)) for p in pairs) >= 2*count
    return pairs


def twice(z):
    """Twice the eight-state price, with parity in the high bit."""
    return 2 if z & 4 else 3*int(z != 0)


def certify_positive(matrix):
    """Successive exact rational Schur complements."""
    a = [list(map(Fraction, row)) for row in matrix]
    for k in range(len(a)):
        assert a[k][k] > 0
        for i in range(k+1, len(a)):
            for j in range(k+1, len(a)):
                a[i][j] -= a[i][k]*a[k][j]/a[k][k]


def rounded(gram, scale, Q):
    n = len(gram)
    ix = range(n)
    assert Q >= 64*n*n and scale % (Q*Q) == 0
    assert all(gram[i][i] == 3*scale//4 for i in ix)
    certify_positive([[(7*scale//8 if i == j else 0)-gram[i][j] for j in ix] for i in ix])
    with localcontext() as ctx:
        ctx.prec = 56
        c = [[Decimal(0)]*n for _ in ix]
        for i in ix:
            for j in range(i, n):
                u = Decimal((15*scale//16 if i == j else 0)-gram[i][j])/scale
                u -= sum(c[k][i]*c[k][j] for k in range(i))
                c[i][j] = u.sqrt() if i == j else u / c[i][i]
        mat = [[round(Q*v) for v in row] for row in c]
    assert max(abs(v) for row in mat for v in row) <= Q+1
    rem = [[scale*(i == j)-gram[i][j]
            - (scale//(Q*Q))*sum(r[i]*r[j] for r in mat) for j in ix] for i in ix]
    for i, row in enumerate(rem):
        assert sum(abs(a-(scale//16 if i == j else 0)) for j, a in enumerate(row)) <= scale//32
        assert sum(abs(a) for j, a in enumerate(row) if j != i) <= row[i]
    return mat, rem


def collect(terms, rem, bits):
    for i, row in enumerate(rem):
        c = sum(max(0, v) for j, v in enumerate(row) if i != j)
        f = [sum(v*b for v, b in zip(row, x))-c for x in zip(*bits)]
        assert all((2*u-1)*v >= 0 for u, v in zip(bits[i], f))
        for bit in (0, 1):
            a = [abs(v)*(u == bit) for u, v in zip(bits[i], f)]
            b = [int(u != bit) for u in bits[i]]
            terms.extend(((a, b), (b, a)))


def branch(terms, raw, p, flip):
    for a, b in raw:
        for flag in (0, 1):
            left = [v*(z == flag) for z, v in zip(p, a)]
            right = [v*(z == (flag ^ flip)) for z, v in zip(p, b)]
            if any(left) and any(right):
                terms.append((left, right))


def block(hashes, scale, Q, rng):
    n = len(hashes[0][0])
    words = range(1 << n)
    p = list(map(parity, words))
    bits = [[(x >> i) & 1 for x in words] for i in range(n)]
    gram = [[0]*n for _ in range(n)]
    lifts = Counter()
    aux = Counter()
    states = Counter()
    for cols, w in hashes:
        assert w % 16 == 0
        labels = tuple(image(cols, x) for x in words)
        states[labels] += w
        signs = [rng.choice((-1, 1)) for _ in range(n)]
        first = None
        for u in range(4):
            b = [signs[i]*(1-2*parity(u & v)) for i, v in enumerate(cols)]
            for i in range(n):
                for j in range(n):
                    gram[i][j] += 3*(w//16)*b[i]*b[j]
            raw = [sum(a*((x >> i) & 1) for i, a in enumerate(b)) for x in words]
            assert list(map(lambda z: z % 2, raw)) == p
            val = tuple((z-t)//2 for z, t in zip(raw, p))
            lifts[val] += 3*(w//4)
            low = tuple(z % 2 for z in val)
            if not u:
                first = low
                aux[labels, first] += 3*w
            assert all(low[x] == (first[x] ^ parity(u & labels[x])) for x in words)
    mat, rem = rounded(gram, scale, Q)
    same = []
    collect(same, rem, bits)
    for row in mat:
        val = [sum(a*((x >> i) & 1) for i, a in enumerate(row)) for x in words]
        fold(same, val, scale//(Q*Q), False)
    for val, w in lifts.items():
        fold(same, val, w, True)
    for (labels, first), w in aux.items():
        for v, a in set(zip(labels, first)):
            same.append(([w*((u, z) == (v, a)) for u, z in zip(labels, first)],
                         [int(u == v and z != a) for u, z in zip(labels, first)]))
    diff = []
    assert prefix(diff, bits, scale) == p
    terms = []
    branch(terms, same, p, 0)
    branch(terms, diff, p, 1)
    bound = (4*n + 2*n*(1+(n*(Q+1)-1).bit_length())
             + 8*len(hashes)*(1+(2*n-1).bit_length()))
    assert len(terms) <= 2*(bound+4*(n-1))

    def goal(x, y):
        z = x ^ y
        cost = sum((w//2)*twice((p[z] << 2) | labels[z]) for labels, w in states.items())
        return scale*z.bit_count()-cost

    check(terms, n, goal)
    return terms, any(gram[i][j] for i in range(n) for j in range(i))


def row_split(terms, states, cost):
    """One nonnegative term per attainable row state."""
    for s in set(states):
        right = [cost(s, t) for t in states]
        assert min(right) >= 0
        if any(right):
            terms.append(([int(v == s) for v in states], right))


def replay(letters, width, seed):
    rng = Random(seed)
    n = len(letters[0][1])
    assert all(len(cols) == n and max(cols) < (1 << d) for d, cols, _, _ in letters)
    D = sum(1 << d for d, _, _, _ in letters)
    words = range(1 << n)
    total = sum(w for _, _, w, _ in letters)
    Q = 64*width*width
    scale = 16*Q*Q*total*max(t for _, _, _, t in letters)
    families = []
    projections = []
    for d, cols, weight, t in letters:
        pairs = bank(d, t, rng)
        families.append((cols, pairs, weight*scale//total))
        for pair in pairs:
            masks = tuple(project(pair, c) for c in cols)
            projections.append((masks, weight*scale//(total*t)))
    assert sum(w for _, w in projections) == scale
    raw = []
    offdiag = 0
    ranges = []
    for start in range(0, n, width):
        end = min(start+width, n)
        ranges.append((start, end))
        proj = [(a[start:end], w) for a, w in projections]
        local, nontrivial = block(proj, scale, Q, rng)
        offdiag += nontrivial
        ids = [(x >> start) % (1 << (end-start)) for x in words]
        for u, v in local:
            raw.append(([u[j] for j in ids], [v[j] for j in ids]))
    before = len(raw)
    merged = Counter()
    for cols, w in projections:
        merged[cols] += w
    for cols, w in merged.items():
        old = [0]*len(words)
        for start, end in ranges:
            z = [(x >> start) % (1 << (end-start)) for x in words]
            new = [(parity(x) << 2) | image(cols[start:end], x) for x in z]
            if start:
                states = list(zip(old, new))

                def price(s, t):
                    a, b = s[0] ^ t[0], s[1] ^ t[1]
                    return (w//2)*(twice(a)+twice(b)-twice(a ^ b))

                row_split(raw, states, price)
            old = [a ^ b for a, b in zip(old, new)]
        assert old == [(parity(x) << 2) | image(cols, x) for x in words]
    after = len(raw)
    assert after-before <= 64*(len(ranges)-1)*len(projections)
    for cols, pairs, w in families:
        freq = Counter(pairs)
        tab = [(parity(x), image(cols, x)) for x in words]

        def excess(s, t):
            a, b = s[0] ^ t[0], s[1] ^ t[1]
            value = sum(cnt*twice((a << 2) | project(h, b)) for h, cnt in freq.items())
            return (w//(2*len(pairs)))*value - w*int(b != 0)

        row_split(raw, tab, excess)
    assert len(raw)-after <= 2*D

    def target(x, y):
        z = x ^ y
        return scale*z.bit_count() - sum(w*bool(image(c, z)) for c, _, w in families)

    pairs = check(raw, n, target)
    zeros = sum(target(0, 1 << i) == 0 for i in range(n))
    print(f"N={n} L={len(letters)} D={D} signed hashes={len(projections)} "
          f"blocks={len(ranges)} off-diagonal Gram blocks={offdiag} saturated={zeros} "
          f"terms={before}+{after-before}+{len(raw)-after} pairs={pairs}")
    return offdiag


if __name__ == "__main__":
    assert all(twice(a ^ b) <= twice(a)+twice(b) for a, b in product(range(8), repeat=2))
    assert Fraction(3, 4)*Fraction(13, 12)*Fraction(32, 31)**2 < Fraction(7, 8)
    assert Fraction(243, 256)**16 < Fraction(1, 2)
    count = replay([(0, [0], 1, 1)], 1, 10)
    count += replay([(2, [1, 2], 1, 128), (2, [1, 1], 1, 128),
                     (2, [1, 1], 1, 128)], 2, 13)
    count += replay([(2, [1, 1, 2, 2, 3, 3], 1, 128),
                     (2, [1, 2, 1, 3, 2, 3], 1, 128),
                     (2, [1, 2, 3, 1, 2, 3], 1, 128)], 3, 31)
    count += replay([(4, [1, 3, 5, 9, 15, 0, 1], 5, 256),
                     (1, [1, 1, 0, 1, 1, 0, 1], 2, 128),
                     (2, [2, 1, 1, 1, 1, 2, 0], 1, 64)], 3, 29)
    count += replay([(3, [1, 1, 2, 4, 5, 7], 1, 512)], 6, 47)
    assert count >= 4
