"""Actual separate row and column dictionaries for the dilated tuple box.

Use doubled integer prices, delta=1/2. The small case exhausts all
corner columns and sign rows. Larger sizes sample exact dot products.
"""

from itertools import product
from random import Random


# Quadrant numbers in (14), signed and one-based.
TRIPLES = [
    ((1, 4), (1, 4), (1, 4)),
    ((3, 4), (1,), (3, -4)),
    ((1,), (2, -4), (2, 4)),
    ((4,), (3, -1), (1, 3)),
    ((1, 2), (4,), (2, -1)),
    ((3, -1), (1, 2), (4,)),
    ((2, -4), (3, 4), (1,)),
]


def signed(d, sign):
    return [(i, s*sign) for i, s in d]


def linear_read(form, a):
    return sum(s*a[i] for i, s in form)


def pick(data, spec, combine):
    n = len(data)//2
    out = []
    for i, j in product(range(n), repeat=2):
        def get(k):
            a, b = divmod(abs(k)-1, 2)
            return data[i+a*n][j+b*n]
        u = get(spec[0])
        out.append(u if len(spec) == 1 else combine(u, get(spec[1]), 1 if spec[1] > 0 else -1))
    return [out[i:i+n] for i in range(0, n*n, n)]


def make_net(n):
    """Index zero is a constant. Pair of words per sign, low bit first."""
    next_wire = n*n+1
    gates, leaves = [], []

    def adder(a, b, c):
        nonlocal next_wire
        parity, carry = [], [0]
        for h in range(max(map(len, (a, b, c)))):
            inp = tuple(word[h] if h < len(word) else 0 for word in (a, b, c))
            gates.append((inp, next_wire))
            parity.append(next_wire)
            carry.append(next_wire+1)
            next_wire += 2
        return (parity, carry)

    def merge(a, b, sign):
        out = []
        for k in range(2):
            w1, w2 = a[k]
            w3, w4 = b[k if sign == 1 else 1-k]
            p, c = adder(w1, w2, w3)
            out.append(adder(p, c, w4))
        return out

    def recurse(first, second, third):
        if len(first) == 1:
            for k, pair in enumerate(first[0][0]):
                for word in pair:
                    for h, idx in enumerate(word):
                        if idx:
                            leaves.append((idx, (1-2*k)*2**h, second[0][0], third[0][0]))
            return
        for a, b, c in TRIPLES:
            recurse(pick(first, a, merge),
                    pick(second, b, lambda f, g, s: f+signed(g, s)),
                    pick(third, c, lambda f, g, s: f+signed(g, s)))

    inputs = [[[([i*n+j+1], [0]), ([0], [0])] for j in range(n)] for i in range(n)]
    basis = [[[(i*n+j, 1)] for j in range(n)] for i in range(n)]
    recurse(inputs, basis, basis)
    load = [0]*next_wire
    for idx, coef, _, _ in leaves:
        load[idx] += 3*n*n*abs(coef)
    for inp, o in reversed(gates):
        for idx in inp:
            load[idx] += load[o] + load[o+1]
    return gates, leaves, load


def evaluate(inputs, gates):
    vals = [0, *inputs]
    for inp, o in gates:
        assert len(vals) == o
        s = sum(vals[i] for i in inp)
        vals.extend((s % 2, s//2))
    return vals


def factors(n):
    gates, leaves, load = make_net(n)
    d = n.bit_length()-1
    assert 2**d == n and max(load[1:n*n+1]) <= 36**d*n*n*3
    H = 3*(36**d*n+1)
    P = 3*n*n+1
    pairs = list(product(range(n), repeat=2))

    def put(vec, key, val):
        assert val >= 0 and key not in vec
        if val:
            vec[key] = val

    def row(A, X):
        vec = {}
        vals = evaluate(A, gates)
        R = [sum(X[a*n:(a+1)*n]) for a in range(n)]
        put(vec, "penalty", P)
        put(vec, "none", P-sum(X))
        for k, value in enumerate(X):
            put(vec, ("edge", k), value)
        for k, (_, a) in enumerate(pairs):
            e = H*abs(2*(1-A[k])*R[a]-n)
            put(vec, ("left", k, A[k]), R[a])
            put(vec, ("rest", k, A[k]), e-R[a]-load[k+1])
        for inp, o in gates:
            put(vec, ("gate", o, tuple(vals[i] for i in inp)), 1)
        for k, (idx, coef, f, _) in enumerate(leaves):
            for sign in (-1, 1):
                put(vec, ("out", k, vals[idx], sign), 3*n*abs(coef)+sign*coef*linear_read(f, X))
        return vec

    def column(B, word):
        vec = {}
        vals = evaluate(B, gates)
        y, x, v = word[:n], word[n:2*n], word[2*n:]
        u = sum(y)
        put(vec, "penalty", (u-1)**2 if u else 0)
        put(vec, "none", int(not u))
        for k, (a, j) in enumerate(pairs):
            d = int(not u)-x[a]*v[j]+sum(y[i]*(v[j] if B[i*n+a] else x[a]) for i in range(n))
            put(vec, ("edge", k), d)
        for k, (i, a) in enumerate(pairs):
            put(vec, ("left", k, 1-B[k]), 1-(1-2*B[k])*y[i]*x[a])
            put(vec, ("rest", k, 1-B[k]), 1)
        for inp, o in gates:
            for pat in product((0, 1), repeat=3):
                t = sum(int(vals[i] != b) for i, b in zip(inp, pat))
                s = sum(pat)
                z = (load[o]+load[o+1])*t
                z -= load[o]*(s % 2 != vals[o])+load[o+1]*(s//2 != vals[o+1])
                put(vec, ("gate", o, pat), z)
        Y = [y[i]*v[j] for i, j in pairs]
        for k, (idx, _, _, g) in enumerate(leaves):
            for sign in (-1, 1):
                # Twice the column value in (12).
                put(vec, ("out", k, 1-vals[idx], sign), n+sign*(1-2*vals[idx])*linear_read(g, Y))
        return vec

    def check(A, X, B, word, f, g):
        y, x, v = word[:n], word[n:2*n], word[2*n:]
        score = P*(1-(sum(y)-1)**2)+sum(X[a*n+j]*x[a]*v[j] for a, j in pairs)
        score -= sum(y[i]*X[a*n+j]*(v[j] if A[i*n+a] else x[a])
                     for i, a, j in product(range(n), repeat=3))
        loss = sum(H*abs(2*(1-A[k])*sum(X[a*n:(a+1)*n])-n)
                   for k, (_, a) in enumerate(pairs) if A[k] != B[k])
        actual2 = sum((1 if key[0] == "out" else 2)*value*g.get(key, 0)
                      for key, value in f.items())
        assert actual2 == 2*(P-score+loss)
        assert (actual2 == 0) == (A == B and score == P)
        return int(actual2 == 0)

    return row, column, check, len(gates), len(leaves)


def run(n, sample):
    row, column, check, gates, leaves = factors(n)
    tests = ties = 0
    if not sample:
        labels = list(product((0, 1), repeat=n*n))
        cols = [(B, c, column(B, c)) for B in labels for c in product((0, 1), repeat=3*n)]
        for A, X in product(labels, product((1, 3), repeat=n*n)):
            f = row(A, X)
            for B, c, g in cols:
                ties += check(A, X, B, c, f, g)
                tests += 1
    else:
        rng = Random(144+n)

        def bits(k):
            return tuple(rng.randrange(2) for _ in range(k))

        for k in range(sample):
            A = bits(n*n)
            X = tuple(1+2*b for b in bits(n*n))
            B = A if k % 4 == 0 else bits(n*n)
            c = (1,)+(0,)*(n-1)+A[:n]+bits(n) if k % 4 == 0 else bits(3*n)
            ties += check(A, X, B, c, row(A, X), column(B, c))
            tests += 1
    print(f"side {n}, {gates} adders, {leaves} terms, {tests} dot products, {ties} ties")


if __name__ == "__main__":
    run(2, 0)
    run(4, 64)
    run(8, 8)
