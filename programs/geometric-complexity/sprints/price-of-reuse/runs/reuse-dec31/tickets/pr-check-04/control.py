"""Exact controls for the fixed-column and length arguments. No optimizer needed."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product

# This is a small, expensive all-price example. At this n the theorem's k
# is zero. Its purpose is to test the geometric identities and payments.
N_BITS, D, M = 18, 6, 6
LAM, LONG, DEN = N_BITS**9, 10**40, 10**90
MASKS = range(1 << D)
SAMPLE = [(x, -1) for x in MASKS if x.bit_count() <= 2]
SAMPLE += [(x, j) for x in MASKS if x.bit_count() <= 1 for j in range(M)]
N = len(SAMPLE)
assert N == 64


def leaf(h, a):
    # The path uses mask 1 at both stages. Only the current mask changes.
    return (a, 1) if h == 0 else (1, a)


def matched(v, x, j):
    return x, j, tuple((a & x).bit_count() for a in v)


def probe(h, x, j):
    return x, j, ((1, 0) if h == 0 else (x & 1, 1))


# Q is a sum of two segments. One matched old direction per end.
OLD = [matched(leaf(h, 0), 1, -1) for h in range(2)]


@cache
def price(h, a, j, word):
    x, y, registers = word
    w = 0
    for stage, mask in enumerate(leaf(h, a)[:h+1]):
        z = (mask & x).bit_count() - registers[stage]
        for p in range(M):
            f = z * (z + 1) // 2 - z * (y == p)
            assert f >= 0
            w = (7 + p + 2*stage) * w + f
            if (stage, p) == (h, j):
                return w
        w = 29*w + z*z
    raise AssertionError


@cache
def component_words(v):
    return tuple(matched(v, x, j) for x, j in SAMPLE)


@cache
def old_payments(h, a, j, v):
    # Old upper endpoints are taken exactly when the counts agree at
    # every stage. The opposite bounds have zero multiplier.
    return tuple((1+LAM)*LONG*price(h, a, j, word)
                 if word == matched(v, *word[:2]) else 0 for word in OLD)


@cache
def negative_total(h, a, j, v):
    # N times the gap. The zero word and zero old contribution always win.
    return (N * sum(old_payments(h, a, j, v)) +
            LAM * sum(price(h, a, j, u) for u in component_words(v)))


def raw(h, a, j, v):
    # Q_* uses two nonnegative coordinates per simplex word. The lifted
    # unit mass is divided in proportions (DEN-1)/DEN and 1/DEN.
    # Store N*DEN times each payment. All unlisted entries are zero.
    y = {('old', i): N*DEN*z for i, z in enumerate(old_payments(h, a, j, v))}
    for u in component_words(v):
        z = LAM * price(h, a, j, u)
        y[u, 0], y[u, 1] = z*(DEN-1), z
    assert sum(y.values()) == DEN*negative_total(h, a, j, v)
    return y


def positive_gap(h, a, j, v, u):
    # N times the gap at the one output q_v + p(u). The target simplex
    # preimage has weights LAM/((1+LAM)*N) per component and 1/(1+LAM)
    # on the probe. Add coincident weights.
    return negative_total(h, a, j, v) + N * price(h, a, j, u)


@cache
def scalar(h, j, v, u):
    # N times the slack of a common lower bound. One upper bound per
    # sibling price. The minimum is a fixed function of the output.
    return min(positive_gap(h, a, j, v, u) for a in MASKS)


def check_witness(h, j, code):
    # Positive lower-bound multipliers are tied at one. Break ties in
    # consecutive pairs (2c+1, 2c). Initial data are empty for every j.
    v, a = 2*code, 2*code+1
    end = leaf(h, v)
    for mask, x in ((a, 0), (v, 1)):
        hist = leaf(h, mask)
        u = probe(h, x, j)
        assert mask & x == 0 and negative_total(h, mask, j, hist) == 0
        assert scalar(h, j, hist, u) == positive_gap(h, mask, j, hist, u) == N
        for i in range(h+1):
            for p in range(M if i < h else j):
                assert scalar(i, p, hist, u) == 0
    assert a & 1 and price(h, a, j, probe(h, 1, j)) == 0
    assert positive_gap(h, a, j, end, probe(h, 1, j)) == negative_total(h, a, j, end)
    y = raw(h, a, j, end)
    assert sum(y.values()) >= N*DEN
    return y


def mixed(h, j, code, y):
    # At each end, take the signed sum of four actual component slacks.
    # Each simplex copy's component slack is N times its average at
    # this label and zero elsewhere. Each old slack is constant.
    end = leaf(h, 2*code)
    for i in range(D):
        def value(x, p, c):
            u = matched(end, x, p)
            return y[u, c]

        def direction(c):
            return (value(1 << i, j, c) - value(1 << i, -1, c)
                    - value(0, j, c) + value(0, -1, c))

        delta = int(i == 0)
        assert direction(0) + direction(1) == -LAM*DEN*delta
        # Precisely the tiny nonzero payments fall below the unit threshold.
        assert direction(0) == -LAM*(DEN-1)*delta
        assert abs(F(direction(0), LAM*DEN) + delta) <= F(1, DEN)
    assert all(y[u, 1] < N*DEN for u in component_words(end))
    assert all(y[u, 0] == 0 or y[u, 0] >= N*DEN for u in component_words(end))
    assert any(0 < y[u, 1] < N*DEN for u in component_words(end))


# Two separate disjoint intervals reserved for each pair support {0,i}.
# Each of these codes omits i from its end mask.
PAIR_CODES = ((2, 4), (1, 5), (8, 9), (16, 17), (3, 6))


def fixed_columns():
    stats = Counter()
    witnesses = {}
    for h, j in product(range(2), range(M)):
        all_y = []
        for code in range(32):
            y = check_witness(h, j, code)
            mixed(h, j, code, y)
            all_y.append(y)
            stats['switches'] += 1
            stats['mixed coordinates'] += D
        v = leaf(h, 0)
        original = all_y[0]
        edges = {l for l, z in original.items() if z >= N*DEN}
        assert ('old', h) in edges and original['old', h] >= LONG*N*DEN
        # Each interval is assigned to a single physical edge once.
        pairs = {(matched(v, 1 | (1 << (i+1)), -1), 0): codes
                 for i, codes in enumerate(PAIR_CODES)}
        assert set(pairs) <= edges
        unused = iter(sorted(set(range(32)) - {z for cs in PAIR_CODES for z in cs}))
        paid = {}
        for l in sorted(edges, key=repr):
            codes = pairs[l] if l in pairs else (next(unused), next(unused))
            for c in codes:
                assert c not in paid and all_y[c][l] >= N*DEN
                paid[c] = l
        assert set(paid.values()) == edges
        for cnt in Counter(paid.values()).values():
            assert cnt == 2 and cnt**128 > 2**D and cnt**256 > 2**D
        stats['paid edges'] += len(edges)
        stats['whole demands'] += len(paid)
        witnesses[h, j] = edges, v, probe(h, 1, j)
    for (h, j), (e, _, _) in witnesses.items():
        for (r, _), (f, v, u) in witnesses.items():
            cross = raw(h, 1, j, v)
            assert scalar(h, j, v, u) <= positive_gap(h, 1, j, v, u)
            if h < r:
                assert not (e & f) and not any(cross.values())
            stats['crosses per side'] += 1
    print('fixed columns', dict(stats))


def norm_sq(x):
    return sum(t*t for t in x)


def averages():
    # Verify the exact second moment for signed, repeated and nearly
    # cancelling summands. Zero-length terms have weight zero.
    e = F(1, 10**15)
    tests = [
        [((3, 4), 5), ((-5, 0), 5), ((0, -2), 2), ((0, 0), 0)],
        [((1-e*e, 2*e), 1+e*e), ((-1, 0), 1), ((0, -e), e)],
        [((1, 0), 1), ((1, 0), 1), ((-2, 0), 2), ((0, 0), 0)],
        [((0, 0), 0)],
    ]
    counts = Counter()
    for vectors in tests:
        assert all(norm_sq(x) == w*w for x, w in vectors)
        z = tuple(sum(vals) for vals in zip(*(x for x, _ in vectors)))
        mass = sum(w for _, w in vectors)
        if not mass:
            assert norm_sq(z) == 0
            counts['zero cases'] += 1
            continue
        atoms = [(tuple(t*F(mass, w) for t in x), F(w, mass)) for x, w in vectors if w]
        for r in range(1, 6):
            second = F(0)
            for sample in product(atoms, repeat=r):
                error = list(z)
                prob = F(1)
                for u, p in sample:
                    prob *= p
                    error = [a-b/r for a, b in zip(error, u)]
                second += prob*norm_sq(error)
                counts['ordered samples'] += 1
            assert r*second == mass**2 - norm_sq(z)
            counts['moments'] += 1
    print('averages', dict(counts))


def scales():
    cases = 0
    for k in range(4, 257):
        for s in range(1, k//4 + 1):
            quota = k//(4*s)
            assert quota >= 1 and 8*s*quota >= k
            assert k//4 + s*(2*quota-1) <= k
            cases += 1
    # A fixed coordinate list. For x all ones, the exact squared
    # distance to any k-coordinate span plus the cube is 9(d-k)/16.
    # With one packed group per s coordinates the free part can cancel.
    for d, k in ((16, 8), (48, 16), (96, 32)):
        for s in range(1, k//4 + 1):
            q = k//(4*s)
            assert 9*(d-k)*65536 >= 16*d
            assert (d-k//4-s*(q-1))*9*65536 >= 16*q*d
    # The rounded-net Hamming factor and the alternative bad coordinates.
    assert 1025**1024 < 4 * 1024**1024
    for r in (32, 64, 128, 256):
        n = 2**r
        d, k = 2*(n//6), (2*(n//6))//(256*r)
        # Test M=5*n^3. Bound log2(12*(M+1)) by 3*r+7.
        assert 12*(5*n**3+1) <= 2**(3*r+7)
        assert 1024*(r+k*(3*r+7)) + 13*d < 32*d
    print('floor and generator budgets', cases)


if __name__ == '__main__':
    fixed_columns()
    averages()
    scales()
