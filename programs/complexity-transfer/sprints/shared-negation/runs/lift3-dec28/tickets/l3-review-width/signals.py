"""Tiny positive image tables with actual affine gates and actual two-step routing.

Each integer field has one wire per label. Bit masks select fixed groups
of wires. The only Boolean operations on variable wires are AND and OR.
State dictionaries use explicit indices. Counting and selecting the live
indices are checked separately. Caching identical inputs is for speed only.
"""
from collections import Counter
from functools import cache, reduce
from itertools import product
from operator import or_

J = range(3)
E = (1, 2, 7)
C = (1, 0, 2, 0)
H = ((1, 6), (2, 5), (3, 4))
# Cyclic permutations of the three nonzero two-bit labels.
PERM = ((0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))
NAMES = (0, 1, 2, 4, 8)
KEYS = tuple(product(J, J, NAMES))
FULL = 15
EMPTY = (0,) * 7
stats = Counter()


def either(xs):
    return reduce(or_, xs, 0)


def vote(t):
    a, b, c = t
    return (a & b) | (c & (a | b))


def union(tables):
    return tuple(map(either, zip(*tables)))


def ballot(tables):
    return tuple(map(vote, zip(*tables)))


def value(rows, x):
    return sum(((r & x).bit_count() % 2) << i for i, r in enumerate(rows))


def encode(l, points):
    cells = list(EMPTY)
    for x in points:
        h = 1 << value(H[l], x)
        cells[0] |= h
        for i in J:
            cells[1 + 2*i + (x >> i & 1)] |= h
    return tuple(cells)


def forward(n, S):
    if n == 0:
        return S, 0
    half = 1 << (n-1)
    a, b = forward(n-1, S & ((1 << half)-1))
    c, d = forward(n-1, S >> half)
    return (a | c) | ((a | d) << half), (b | d) | ((b | c) << half)


def backward(n, zero, one):
    if n == 0:
        return zero
    half = 1 << (n-1)
    a, b = zero & ((1 << half)-1), one & ((1 << half)-1)
    c, d = zero >> half, one >> half
    return (backward(n-1, a & c, b & d)
            | (backward(n-1, a & d, b & c) << half))


@cache
def affine(n, x, y):
    a, b = forward(n, x)
    c, d = forward(n, y)
    return backward(n, (a & c) | (b & d), (a & d) | (b & c))


def complete(t):
    return t[0] & (t[1] | t[2]) & (t[3] | t[4]) & (t[5] | t[6])


@cache
def join(s, t):
    left, right = complete(s), complete(t)
    z = [affine(2, left, right)]
    # The value-one half begins after all four label positions.
    for i in (1, 3, 5):
        a = (s[i] & left) | ((s[i+1] & left) << 4)
        b = (t[i] & right) | ((t[i+1] & right) << 4)
        out = affine(3, a, b)
        z.extend((out & FULL, out >> 4))
    return tuple(z)


def linear(t, row):
    a, b = FULL, 0
    for i in J:
        if row >> i & 1:
            c, d = t[2*i+1:2*i+3]
            a, b = (a & c) | (b & d), (a & d) | (b & c)
    return a, b


def reindex(mask, perm):
    return either(((mask >> i) & 1) << j for i, j in enumerate(perm))


def hop(t, i):
    # Route the entire record and its carried key. Both parents are
    # permitted to contribute to either of the two destination addresses.
    step = 1 << i
    low = sum(1 << h for h in range(4) if h & step == 0)
    high = FULL ^ low
    nz, yes = t[7+2*i:9+2*i]
    out = []
    for field in t:
        z, o = field & t[0] & nz, field & t[0] & yes
        out.append((z & low) | ((z & high) >> step)
                   | (o & high) | ((o & low) << step))
    return tuple(out)


def route(t, new, U, V):
    # For a linear permutation on two bits the images of 01,10
    # select the source rows whose parity gives a new key bit.
    payload = list(t)
    for i in (0, 1):
        row = (H[new][0] if V[1] >> i & 1 else 0) ^ (H[new][1] if V[2] >> i & 1 else 0)
        payload.extend(linear(t, row))
    payload = tuple(reindex(z, U) for z in payload)
    out = hop(hop(payload, 0), 1)
    inv = tuple(V.index(i) for i in range(4))
    return tuple(reindex(z, inv) for z in out[:7])


@cache
def switch(t, new):
    # For a single nonzero difference, only one choice of U sends
    # its nonzero old label to 01, the only possible mid-step loss.
    return ballot([route(t, new, U, V) for U, V in zip(PERM, PERM)])


def request(tab, k, l, word):
    result = tab[k, l, 0]
    for u in NAMES[1:]:
        if u & word:
            result = join(result, tab[k, l, u])
    return result


def member(tab, v):
    def read(t):
        return int(bool(t[0] & t[1+(v & 1)] & t[3+(v >> 1)] & t[5]))
    return either(vote([read(request(tab, k, l, value(C, v))) for l in J]) for k in J)


@cache
def filter_row(t, delta, r, rhs):
    z = [t[0]]
    for i in J:
        a, b = t[1+2*i:3+2*i]
        z.extend((b, a) if delta >> i & 1 else (a, b))
    ok = complete(t) & t[5] & linear(z, C[r])[(rhs >> r) & 1]
    return tuple(v & ok for v in z)


@cache
def increment(items, r, col):
    tab = dict(zip(KEYS, items))
    output = dict.fromkeys(KEYS, EMPTY)
    for j, k in product(J, J):
        casts = [dict.fromkeys(product(J, NAMES), EMPTY) for _ in J]
        for l, lam, c in product(J, range(2), range(2)):
            delta = lam*col + 4*c
            common = request(tab, k, l, value(C, lam*col) ^ (E[j]*c))
            for name in NAMES:
                t = filter_row(join(common, tab[k, l, name]), delta, r, name ^ (E[j]*c))
                for new in J:
                    idx = new, name
                    casts[l][idx] = union([casts[l][idx], switch(t, new)])
        for m, name in product(J, NAMES):
            out = ballot([cast[m, name] for cast in casts])
            output[j, m, name] = union([output[j, m, name], out])
    return output


def guard(tab):
    return any(all(vote([int(bool(tab[j, l, R][0])) for l in J]) for R in NAMES)
               for j in J)


def step(states, col, bit, p, rest, a):
    new = {}
    for (w, r), tab in states.items():
        for use, inc in ((0, 0), (1, 0), (1, 1)):
            if use > bit or w+use > p or w+use+rest < a:
                continue
            if use and not inc and not member(tab, col):
                continue
            src = increment(tuple(tab.values()), r, col) if inc else tab
            slot = (w+use, r+inc)
            dest = new.setdefault(slot, dict.fromkeys(KEYS, EMPTY))
            for idx in KEYS:
                dest[idx] = union([dest[idx], src[idx]])
    return new


# The checks following this point can read the mathematical spaces.
def oracle(cols, mask):
    W = {0}
    for i, col in enumerate(cols):
        if mask >> i & 1:
            W |= {x ^ col for x in W}
    return W


@cache
def fiber(W, r, j, name):
    return tuple(y+4*z for y in W for z in (0, 1)
                 if (value(C, y) ^ (E[j]*z) ^ name) % (1 << r) == 0)


def inspect(W, r, t, exact):
    hit = False
    for j in J:
        hit |= all(fiber(W, r, j, R) for R in NAMES)
        ker = fiber(W, r, j, 0)
        good = [l for l in J if all(not x or value(H[l], x) for x in ker)]
        assert len(good) >= 2
        for l, R in product(J, NAMES):
            ideal = encode(l, fiber(W, r, j, R))
            out = t[j, l, R]
            if l not in good:
                stats['unchecked maps with wrong table'] += int(out != ideal)
                continue
            assert all((x | y) == y for x, y in zip(out, ideal))
            assert not exact or out == ideal
            stats['reliable comparisons'] += 1
            stats['exact path tables'] += int(exact)
            stats['strict underfills'] += int(out != ideal)
    assert not guard(t) or hit
    assert not exact or (hit and guard(t))


def audit(cols, mask, a, g):
    initial = {idx: encode(idx[1], (0, 4)) for idx in KEYS}
    states = {(0, 0): initial}
    for i, col in enumerate(cols):
        side = cols[:i+1]
        W = frozenset(oracle(side, mask))
        s = len(W).bit_length()-1
        p = (mask % (2 << i)).bit_count()
        incoming = step(states, col, mask >> i & 1, p, mask.bit_count()-p, a)
        states = {}
        for (w, r), t in incoming.items():
            assert w <= p < w+g and s+w <= r+p
            inspect(W, r, t, (w, r) == (p, s))
            if guard(t):
                assert r <= s+1
                states[w, r] = t
                for v in range(4):
                    found = member(t, v)
                    assert not found or v in W
                    if (w, r) == (p, s):
                        assert bool(found) == (v in W)
            else:
                stats['candidate removed'] += 1
        assert (p, s) in states
    for v in range(4):
        result = any(member(t, v) for t in states.values())
        assert result == (v in W)
        stats['hit' if result else 'miss'] += 1


def challenges():
    # Regression for layout of the coordinate bit on an empty prefix.
    # Four address positions separate the two values of a coordinate.
    for l in J:
        initial = encode(l, (0, 4))
        assert join(initial, initial) == initial
    # For every pair of arbitrary supports on three bits, compare to
    # closure under the ternary affine operation. This is an oracle only.
    for a in range(256):
        left = [x for x in range(8) if a >> x & 1]
        for b in range(256):
            sums = {x ^ y for x in left for y in range(8) if b >> y & 1}
            hull = set(sums)
            while True:
                extended = hull | {x ^ y ^ z for x, y, z in product(hull, repeat=3)}
                if extended == hull:
                    break
                hull = extended
            assert affine(3, a, b) == sum(1 << z for z in hull)
            stats['affine enlargements'] += int(hull != sums)
    # Incomplete sets can grow strictly under the affine operation.
    assert affine(2, 0b0111, 0b0001) == 0b1111
    # At first both points live at 00 and 01. After changing the low
    # bit, they meet at 00. The second move copies both values to both cells.
    source, target = encode(1, (0, 2)), encode(0, (0, 2))
    raw = route(source, 0, PERM[0], PERM[0])
    assert raw != target and raw[3] == raw[4] == 0b0101
    assert switch(source, 0) == target
    print('Lost a digit without basis protection. Voted output is exact.')
    # A local guard test, with no assertion of reachability. Take rank
    # index 3, real span {0,2}, zero projection, one auxiliary bit and
    # replace map zero by the always-zero labelling. Its kernel contains
    # (2,0). Give it arbitrary presence, keeping the other maps exact.
    t = {}
    for j, l, R in KEYS:
        points = [y + 4*z for y in (0, 2) for z in (0, 1) if R % 8 == E[j]*z]
        t[j, l, R] = (1,)*7 if l == 0 else encode(l, points)
    assert all(t[0, 0, R][0] for R in NAMES)
    assert not guard(t)
    print('One arbitrary map passes alone and fails after voting.')


if __name__ == '__main__':
    challenges()
    for cols in [(2, 1, 0, 3), (2, 2, 3, 2), (0, 0, 1, 2)]:
        for g in (1, 2):
            for a, mask in product(range(6-g), range(16)):
                if a <= mask.bit_count() < a+g:
                    audit(cols, mask, a, g)
    print(dict(sorted(stats.items())))
    assert stats['affine enlargements'] == 16928
    assert stats['hit'] + stats['miss'] == 552
    assert all(x > 0 for x in stats.values())
