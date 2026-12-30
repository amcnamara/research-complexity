"""Exact local transfer checks for (6)-(14), no search for unknown directions.

A test descriptor carries the gate bit, the row and the column. The evaluator
enforces the two opposite permissions on each directed product. All rows and
columns are prepared before pairing any two tuples.
"""

from itertools import product
from math import factorial
from random import Random

n = 4  # scalar coordinates in the small transfer test, two blocks of two
I = range(3)
C = range(n)
eye = tuple(tuple(int(i == j) for j in C) for i in C)
zero = (0,)*n


def scale(x, v):
    return tuple(x*t for t in v)


def add(*vs):
    return tuple(map(sum, zip(*vs)))


def sign(x):
    return 1-2*x


def column(m, k):
    return tuple(row[k] for row in m)


def matrices(seed):
    rng = Random(seed)
    return [tuple(tuple(rng.randrange(1, 5) for _ in C) for _ in C) for _ in I]


def linear(x, ops):
    return tuple(add(*(scale(x[i], ops[i][k]) for i in I)) for k in C)


def target(x, z, ops, W):
    mat = linear(x, ops)
    return tuple(add(mat[k], scale(z[k//2], W[k])) for k in C)


def pooled(x, z, t, ops, outside=False):
    T = linear(x, ops)
    slots = {}

    def emit(key, mask, row, col):
        assert key not in slots
        slots[key] = (mask, zero if outside else row, zero if outside else col)

    for i in I:
        for k in C:
            emit(('raw', i, k), x[i] ^ (k % 2), eye[k], scale(sign(x[i]), column(ops[i], k)))
    for j, second in product(range(2), repeat=2):
        f = z[1-j] ^ (z[j] & second) ^ t
        trigger = z[j] ^ (t & second)
        shift = z[j] if second else 0
        for k in (2*j, 2*j+1):
            # S(shift) U and V S(shift)^{-1}, followed by the common sign.
            r1, r2 = eye[k], add(T[k], scale(shift, eye[k]))
            c1, c2 = add(column(T, k), scale(shift, eye[k])), scale(-1, eye[k])
            for bottom, (row, col) in enumerate(((r1, c1), (r2, c2))):
                for member in (0, 1):
                    s = sign(shift) * (sign(f) if member else 1)
                    bit = f ^ (trigger & member)
                    emit(('pair', j, second, k, bottom, member),
                         bit, scale(s, row), scale(s, col))
    return slots


def separate(x, z, t, ops, base, W):
    slots = {}

    def emit(key, mask, row, col):
        for parity in (0, 1):
            label = (key, parity)
            assert label not in slots
            slots[label] = (mask, row if parity == t else zero, col if parity == t else zero)

    for k in C:
        j, p = k//2, k % len(I)
        mixed = k % 2 == 1
        E = add(*(scale(sign(x[i]), ops[i][k]) for i in I)) if mixed else zero
        gamma = z[k//2] ^ t ^ (base % 2)
        for i in I:
            bit = x[i] ^ ((i+k+base) % 2)
            if mixed:
                bit = x[i] ^ gamma ^ (i % 2)
            row = ops[i][k]
            if mixed and i == p:
                row = add(row, scale(-sign(x[p]), E))
            emit(('label', i, k), bit, row, scale(sign(x[i]), eye[k]))
        pivot = x[p] ^ (p % 2)
        emit(('pivot', k), pivot, add(scale(-1, E), scale(-sign(z[j]), W[k])), eye[k])
        emit(('shift', k), pivot ^ z[j], W[k], scale(sign(z[j]), eye[k]))
    return slots


def transmit(left, right, odd, seen):
    ans = [[0]*n for _ in C]
    assert left.keys() == right.keys()
    for key, (bit, a, _) in left.items():
        bit2, _, b = right[key]
        if bit != bit2 and any(a) and any(b):
            # Active directed slot (key, bit); the reverse cannot contribute.
            seen[odd].add((key, bit))
            for i in C:
                for j in C:
                    ans[i][j] += b[i]*a[j]
    return tuple(tuple(line) for line in ans)


def all_pairs():
    points = []
    for base in (0, 1, 2):
        ops = matrices(53+(base % 2))
        for x, z, t in product(product((0, 1), repeat=3), product((0, 1), repeat=2), (0, 1)):
            if sum(x) % 2:
                continue
            W = matrices(107)[0] if base == 1 else eye
            ans = target(x, z, ops, W)
            if base == 2:
                # A further even change outside all designated raw cells.
                ans = tuple(add(row, eye[k] if k < 2 else zero) for k, row in enumerate(ans))
            points.append((base, z, t, ans,
                           pooled(x, z, t, ops, outside=base != 0), separate(x, z, t, ops, base, W)))
    seen, separate_seen = [set(), set()], [set(), set()]
    count = [0, 0, 0]
    miss = None
    for a, b in product(points, repeat=2):
        odd = a[2] ^ b[2]
        want = tuple(add(v, scale(-1, w)) for v, w in zip(a[3], b[3]))
        zero_matrix = (zero,)*n
        p = transmit(a[4], b[4], odd, seen)
        s = transmit(a[5], b[5], odd, separate_seen)
        if odd:
            assert p == s == zero_matrix
            count[0] += 1
        elif not a[0] and not b[0]:
            assert p == s == want
            count[1] += 1
        elif a[0] == b[0]:
            assert s == want
            count[2] += 1
        elif a[0] == 0 and b[0] == 2 and a[1:3] == b[1:3] and s != want:
            miss = (a[:3], b[:3])
        if a[0] or b[0]:
            assert p == zero_matrix
    assert not separate_seen[1]
    assert miss is not None
    common = seen[0] & seen[1]
    shared = {v for v in common if v[0][0] == 'pair'}
    assert len(shared) == 2*2*2*2*n
    print('ordered pairs: odd, inside even, other translated even', count)
    print('paired physical orientations used on both parity relations', len(shared))
    print('finite analogue outside the guaranteed union has a miss', miss)


def tails():
    # For the simple bound on 4^(1/96)*(253/400)^(1/18),
    # exp(1/100) < 100/99. Raise to power 288.
    assert 4**3*253**16*100**288 < 400**16*99**288
    assert 2**34*4**112 < 5**112
    # Exact batching: arbitrary ceil quotients R <= R0, no floating logs.
    for t in range(1, 41):
        m = 17*24*factorial(t)
        for r in range(1, t+1):
            assert m % (24*r) == 0
            assert 12*(m*m//(2*r)) + 2*(m*m//r) == 8*m*m//r
            assert 2*2*m*(m//r) == 4*m*m//r
    for size in (17, 34, 51):
        # Inverse of I+P from an alternating sum around the odd cycle.
        for j in range(size):
            shift = lambda i, k: ((i//17)*17 + (i+k) % 17)
            out = [0]*size
            for i in range(17):
                for s in (0, 1):
                    out[shift(j, i+s)] += (-1)**i
            assert out == [2*int(i == j) for i in range(size)]
    print('sparse constants, 820 batching cases and 102 inverse columns')


if __name__ == '__main__':
    tails()
    all_pairs()
