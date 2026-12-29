"""Replay simultaneous monodromy on the single-fiber top tuples. Python 3.12+."""

from itertools import product


def mul(x, y):
    return tuple(x[j] for j in y)


def inv(word):
    return [-j for j in reversed(word)]


def cycle(*letters):
    a = list(range(5))
    for i, j in zip(letters, letters[1:] + letters[:1]):
        a[i-1] = j-1
    return tuple(a)


e = cycle()
D = mul(cycle(1, 2), cycle(3, 4))
X = mul(cycle(1, 3), cycle(2, 5))
Y = mul(cycle(1, 2), cycle(4, 5))
Z = mul(cycle(1, 5), cycle(2, 4))
h = mul(Z, Y)
R = cycle(1, 4, 3)
seed = (D, X, Y)


def value(word, labels):
    # All inputs are involutions. Tabulate their right action on 60 elements.
    rows = [None] + [STEP[g] for g in labels]
    state = 0
    for j in word:
        state = rows[abs(j)][state]
    return STATES[state]


def labels(n, x):
    return seed + tuple(Z if x >> i & 1 else Y for i in range(n))


def bit(i):
    return [4+i, -3]


def constants():
    # Only the fixed diagonal copy of A5.
    tab = {e: []}
    row = [e]
    for a in row:
        for i, u in enumerate(seed, 1):
            b = mul(a, u)
            if b not in tab:
                tab[b] = tab[a]+[i]
                row.append(b)
    assert len(tab) == 60
    return tab


K = constants()
STATES = list(K)
STEP = {g: [STATES.index(mul(x, g)) for x in STATES] for g in (*seed, Z)}
assert all(mul(g, g) == e for g in STEP)


def conjugate(w, u):
    return u + w + inv(u)


def send(x, y):
    return next(conjugate_word for conjugate_word in K.values()
                if value(conjugate(K[x], conjugate_word), seed) == y)


def switch(w):
    # R^f -> h^f for f in {0,1}. Both constants have order three.
    return (conjugate(w, send(R, cycle(1, 2, 4))) +
            conjugate(w, send(R, cycle(1, 2, 5))))


def transform(a):
    """Walsh coefficients modulo three in binary subset order."""
    t = list(a)
    size = len(t)
    d = 1
    while d < size:
        for j in range(0, size, 2*d):
            for i in range(j, j+d):
                x, y = t[i], t[i+d]
                t[i], t[i+d] = (x+y) % 3, (x-y) % 3
        d *= 2
    assert d == size
    return [(c * size) % 3 for c in t]  # size is its own inverse mod 3


def walk(start, size, middle):
    """Close the Gray walk. The middle words evaluate to powers of R."""
    w = []
    last = 0
    for i in range(size):
        s = i ^ (i >> 1)
        if i:
            w.extend(bit(start+(s ^ last).bit_length()-1))
        w.extend(middle(s))
        last = s
    if last:
        assert last & (last-1) == 0
        w.extend(bit(start+last.bit_length()-1))
    return w


def basic(table):
    coeff = transform(table)
    return walk(0, len(table), lambda s: K[R] * coeff[s])


def cells(k):
    # q rows in each cell. Keep the first r coordinates as binary row indices.
    r = (k.bit_length()-1).bit_length()-1
    q = 1 << r
    patterns = [sum(((j >> i) & 1) << j for j in range(q)) for i in range(r)]
    patterns += [a for a in range(1 << q) if a not in patterns]
    assert len(patterns) <= k
    v = [sum(((a >> j) & 1) << i for i, a in enumerate(patterns)) for j in range(q)]
    for delta in range(0, 1 << k, q):
        yield [x ^ delta for x in v], patterns, delta


def gated(table, k, cell):
    rows, patterns, delta = cell
    active = set(rows)
    gate = switch(basic([int(x in active) for x in range(1 << k)]))
    coeff = [transform(table[x::1 << k]) for x in rows]

    def at(s):
        # Index a sign pattern by its set of negative positions.
        # The sums (+,-), (-,-), (+,+) are respectively 0,1,2 modulo 3.
        w = []
        for pair_index in (0, 1):
            pattern = sum(((0, 1, 0), (1, 1, 0))[pair_index][row[s]] << j
                          for j, row in enumerate(coeff))
            i = patterns.index(pattern)
            u = inv(K[R]) if delta >> i & 1 else K[R]
            w += conjugate(u, bit(i))
        return w

    g = walk(k, len(coeff[0]), at)
    return conjugate(g, gate) + inv(g)


def rotations(table):
    n = len(table).bit_length()-1
    assert len(table) == 1 << n
    if n < 4:
        return basic(table)
    w = []
    for cell in cells(n//2):
        w.extend(gated(table, n//2, cell))
    return w


def simultaneous(table):
    w = []
    for element, letters in K.items():
        if not letters or element not in table:
            continue
        mask = switch(rotations([int(g == element) for g in table]))
        for j in letters:
            w.extend(conjugate(mask, send(h, seed[j-1])))
    return w


def check():
    assert mul(h, R) == mul(mul(R, R), h)
    assert value(switch(K[R]), seed) == h
    assert value(switch([]), seed) == e
    for n in range(4):
        for table in product((0, 1), repeat=1 << n):
            word = switch(rotations(table))
            assert all(value(word, labels(n, x)) == (h if b else e)
                       for x, b in enumerate(table))
    for k in (2, 4):
        counts = [0] * (1 << k)
        for rows, patterns, delta in cells(k):
            for x in rows:
                counts[x] += 1
            for p, i in enumerate(patterns):
                assert all((x ^ delta) >> p & 1 == i >> j & 1
                           for j, x in enumerate(rows))
        assert set(counts) == {1}
    for n in (4, 5, 8):
        table = [(x*x + (x ^ (x >> 3)).bit_count()) % 3 for x in range(1 << n)]
        w = rotations(table)
        assert all(value(w, labels(n, x)) == value(K[R]*c, seed)
                   for x, c in enumerate(table))
        print("ternary", n, "rows", len(table), "letters", len(w))
    # Wrong control: omitting the mask lets nonzero values leak out.
    cell = next(cells(4))
    name = set(cell[0])
    w = gated([1]*256, 4, cell)
    assert all(value(w, labels(8, i)) == (R if (i & 15) in name else e)
               for i in range(256))
    assert value(K[R], labels(8, 2)) != value(w, labels(8, 2))
    n = 6
    table = list(K) + [mul(D, X), mul(X, D), e, h]
    assert table[-4] != table[-3]
    w = simultaneous(table)
    assert all(value(w, labels(n, x)) == g for x, g in enumerate(table))
    print("full table", n, "rows", len(table), "outputs", len(set(table)), "letters", len(w))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    check()
