"""One two-bit readout for overlapping masks. Exact binary linear algebra."""
from itertools import combinations, product
from math import comb
from random import Random


def bits(x):
    while x:
        v = x & -x
        yield v.bit_length()-1
        x ^= v


def combine(rows, x):
    v = 0
    for i in bits(x):
        v ^= rows[i]
    return v


class Echelon:
    def __init__(self, rows=()):
        self.table = {}
        self.null = []
        self.indices = []
        for j, r in enumerate(rows):
            v, a = self.reduce(r, 1 << j)
            if v:
                self.table[v.bit_length()-1] = (v, a)
                self.indices.append(j)
            else:
                self.null.append(a)

    def reduce(self, v, a=0):
        for k in sorted(self.table, reverse=True):
            if v >> k & 1:
                w, b = self.table[k]
                v ^= w
                a ^= b
        return v, a

    def coords(self, v):
        rem, a = self.reduce(v)
        assert not rem
        return a

    def basis(self):
        return [v for v, _ in self.table.values()]


def encode(row):
    return tuple(sum(((x >> b) & 1) << j for j, x in enumerate(row)) for b in (0, 1))


def add(x, y):
    a, b = x
    c, d = y
    return a ^ c, b ^ d ^ (a & c)


def scale(x, t):
    a, b = x
    return ((0, 0), x, (0, a), (a, a ^ b))[t % 4]


def entry(x, j):
    return (x[0] >> j & 1) + 2*(x[1] >> j & 1)


def diagonal(rows):
    """Disjoint row and column pivots. Initial diagonal must be zero."""
    n = len(rows)
    full = (1 << n)-1
    todo = full
    recovered = [0]*n
    while todo:
        protected = todo & -todo
        T = list(rows)
        free = full ^ protected
        while free:
            pick = None
            for bit in (0, 1):
                for i in bits(free):
                    off = T[i][bit] & (free ^ (1 << i))
                    if off:
                        pick = i, next(bits(off))
                        break
                if pick:
                    break
            if not pick:
                break
            i, j = pick
            v = entry(T[i], j)
            free ^= (1 << i) | (1 << j)
            for a in bits(free | protected):
                x = entry(T[a], j)
                assert v != 2 or x % 2 == 0
                factor = x//2 if v == 2 else v*x
                T[a] = add(T[a], scale(T[i], -factor))
        for a in bits((free | protected) & todo):
            recovered[a] = -entry(T[a], a) % 4
        todo &= ~(free | protected)
    return [add(row, scale((1 << i, 0), recovered[i])) for i, row in enumerate(rows)]


def symmetric_lifts(basis, second, gram, W, n, signed):
    """Square-free linearization in degree two or three, projected to matrices."""
    k = len(basis)
    h = list(W)
    if signed:
        h.extend(u & w for u in basis for w in W)
    quotient = Echelon(h)
    mon = [a for d in range(1, 4 if signed else 3)
           for a in combinations(range(k), d)]
    index = {a: i for i, a in enumerate(mon)}
    vals = []
    # Mobius inversion on each support gives its coefficient.
    linear = sum(((gram[i] >> i) & 1) << i for i in range(k))
    tests = [a for a in mon if len(a) <= 2]
    for a in mon:
        x = sum(1 << i for i in a)
        u = combine(basis, x)
        d = combine(second, x)
        for i, j in combinations(a, 2):
            d ^= basis[i] & basis[j]
        value = quotient.reduce((d & ~u) if signed else d)[0]
        if signed:
            if (linear & x).bit_count() % 2 == 0:
                value |= sum(1 << (n+j) for j, t in enumerate(tests)
                             if all(i in a for i in t))
        for r in range(1, len(a)):
            for b in combinations(a, r):
                value ^= vals[index[b]]
        vals.append(value)
    sol = Echelon(vals).null
    m = k+comb(k, 2)
    keep = Echelon([x & ((1 << m)-1) for x in sol]).basis()
    assert len(keep) == k
    spaces = [[1 << i for i in range(k)]]
    for pattern in keep:
        D = [0]*k
        for t in bits(pattern):
            i, j = mon[t][0], mon[t][-1]
            D[i] |= 1 << j
            D[j] |= 1 << i
        # Columns of D S, where S is the parity principal block.
        op = [combine(D, x) for x in gram]
        refined = []
        for space in spaces:
            image = [combine(op, u) for u in space]
            for ys in (image, [a ^ b for a, b in zip(image, space)]):
                part = Echelon(ys).basis()
                if part:
                    refined.append(part)
        assert sum(map(len, refined)) == k
        spaces = refined
    assert len(spaces) == k
    return [part[0] for part in spaces]


def read(M, signed, r=None):
    """Only input to the signed test is the observed mixed matrix."""
    n = len(M)
    words = list(map(encode, M))
    if signed:
        assert all(M[i][i] == 0 for i in range(n))
        words = diagonal(words)
    elif r is not None:
        assert all(sum(row) == r*row[i] for i, row in enumerate(M))
    lo = [row[0] for row in words]
    E = Echelon(lo)
    I = E.indices
    if not I:
        return []
    basis = [lo[i] for i in I]
    second = [words[i][1] for i in I]
    gram = [sum((lo[i] >> j & 1) << a for a, j in enumerate(I)) for i in I]
    W = list(basis)
    for z in E.null:
        v = (0, 0)
        for j in bits(z):
            v = add(v, words[j])
        assert not v[0]
        W.append(v[1])
    W = Echelon(W).basis()
    directions = symmetric_lifts(basis, second, gram, W, n, signed)
    recovered = []
    for x in directions:
        a, d = (0, 0)
        for i in bits(x):
            a, d = add((a, d), words[I[i]])
        if signed:
            restricted = Echelon([w & ~a for w in W])
            assert len(restricted.null) == 1
            d ^= combine(W, restricted.coords(d & ~a))
            assert not (d & ~a)
        else:
            d = 0
            assert r is None or a.bit_count() == r
        recovered.append(tuple((a >> j & 1)-2*(d >> j & 1) for j in range(n)))
    return recovered


def matrix(n, layers, signed):
    return [[0 if signed and i == j else
             sum(sum(t[i]*t[j] for t in layer) << p for p, layer in enumerate(layers))
             for j in range(n)] for i in range(n)]


def exercise(layers, signed):
    n = len(layers[0][0])
    r = None if signed else sum(layers[0][0])
    data = matrix(n, layers, signed)
    if r:
        # The singleton diagonal comes from the pair words.
        for i in range(n):
            diag = data[i][i]
            data[i][i] = 0
            data[i][i], rem = divmod(sum(data[i]), r-1)
            assert rem == 0 and data[i][i] == diag
    for layer in layers:
        proposed = read(data, signed, r)
        assert len(proposed) == len(layer)
        assert all(t in proposed or (signed and tuple(-x for x in t) in proposed)
                   for t in layer)
        for i in range(n):
            for j in range(n):
                if i != j or not signed:
                    v = data[i][j]-sum(t[i]*t[j] for t in proposed)
                    assert v % 2 == 0
                    data[i][j] = v//2
    assert not any(map(any, data))
    return sum(map(len, layers))


def raw():
    # A compressed experiment. A product of the two pattern spaces
    # is unnecessary for the unsigned test with its visible diagonal.
    rng = Random(778)
    k = 7
    R = list(combinations(range(k), 2))+list(combinations(range(k), 3))
    r = sum(0 in row for row in R)
    assert 3*r >= len(R)
    R += [()]*(3*r-len(R))
    assert all(len(a) != 1 for a in R)
    layers = []
    for _ in range(15):
        rng.shuffle(R)
        layers.append([tuple(int(i in row) for row in R) for i in range(k)])
    return exercise(layers, False)


def ternary():
    # Adjacent support columns on sampled five-coordinate
    # patterns. This includes no reliance on supplied diagonals.
    rng = Random(1307)
    k = 5
    n = 180
    layers = []
    signs = [rng.choice((-1, 1)) for _ in range(n)]
    for p in range(11):
        R = [rng.randrange(1 << k) for _ in range(n)]
        layers.append([tuple(signs[j]*((x >> i) & 1) for j, x in enumerate(R))
                       for i in range(k)])
    return exercise(layers, True)


def independent_signs():
    rng = Random(444)
    layers = [[tuple(rng.choice((1, 0, -1)) for _ in range(180)) for _ in range(6)]
              for _ in range(10)]
    return exercise(layers, True)


if __name__ == "__main__":
    print("intersecting whole masks", raw())
    print("overlapping signed terms", ternary())
    print("independent signs", independent_signs())
