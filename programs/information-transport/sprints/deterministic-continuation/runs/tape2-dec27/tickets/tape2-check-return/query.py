"""Independent tests of the implicit-prefix query. Round off both endpoints,
then solve the two coordinate equations together by row reduction.
"""

from collections import Counter
from functools import lru_cache
from itertools import product
from random import Random


def cover(n, lo, hi):
    for j in range(n):
        if lo >= hi:
            return
        if lo % 2:
            yield lo, j
        if hi % 2:
            yield hi-1, j
        lo, hi = (lo+1)//2, hi//2
    if lo < hi:
        yield lo, n


def mul(u, v, modulus):
    acc = 0
    for j in range(v.bit_length()):
        if (v >> j) & 1:
            acc ^= u << j
    while acc.bit_length() >= modulus.bit_length():
        acc ^= modulus << (acc.bit_length()-modulus.bit_length())
    return acc


@lru_cache(None)
def value(model, u, x):
    q, n, modulus, reverse = model
    coefs = [(u >> t) % (1 << q) for t in range(0, n, q)]
    if reverse:
        coefs.reverse()
    acc = 0
    for c in coefs:
        acc = mul(acc, x, modulus) ^ c
    return acc


@lru_cache(None)
def solve(old, new, a, j, x, y, z):
    # The j free low bits give the variables. Put the right side in bit j.
    rows = []
    for model, target in ((old, y), (new, z)):
        base = a << j
        offset = value(model, base, x)
        diffs = [value(model, base + (1 << b), x) ^ offset for b in range(j)]
        for t in range(model[0]):
            row = sum(((v >> t) & 1) << b for b, v in enumerate(diffs))
            rows.append(row | ((((target ^ offset) >> t) & 1) << j))
    pivots = []
    for b in range(j):
        start = len(pivots)
        pivot = next((i for i in range(start, len(rows)) if rows[i] >> b & 1), None)
        if pivot is None:
            continue
        rows[pivot], rows[start] = rows[start], rows[pivot]
        for i, row in enumerate(rows):
            if i != start and row >> b & 1:
                rows[i] ^= rows[start]
        pivots.append(b)
    if 1 << j in rows:
        return None
    return (a << j) + sum((rows[i] >> j) << b for i, b in enumerate(pivots))


def find(old, new, lo, hi, x, y, z):
    Q = 1 << old[0]
    left, right = (lo-x+Q-1)//Q, (hi-x+Q-1)//Q
    for a, j in cover(old[1], left, right):
        row = solve(old, new, a, j, x, y, z)
        if row is not None:
            return row*Q+x
    return None


def coordinate(model, p):
    u, x = divmod(p, 1 << model[0])
    return x, value(model, u, x)


def tests():
    log = Counter()
    for n in range(8):
        for lo in range((1 << n)+1):
            for hi in range(lo, (1 << n)+1):
                pieces = list(cover(n, lo, hi))
                assert len(pieces) <= 2*n+1
                actual = sorted(t for a, j in pieces for t in range(a << j, (a+1) << j))
                assert actual == list(range(lo, hi))
                log['intervals'] += 1
    # Small joint systems, including zero argument, repeated coordinates,
    # different coefficient orders, fixed points and singular reductions.
    models = list(product((2,), (4,), range(4, 8), (False, True)))
    for old, new, x, j in product(models, models, range(4), range(5)):
        for a in range(1 << (4-j)):
            answers = {(value(old, u, x), value(new, u, x))
                       for u in range(a << j, (a+1) << j)}
            for y, z in product(range(4), repeat=2):
                hit = solve(old, new, a, j, x, y, z)
                assert (hit is not None) == ((y, z) in answers)
                if hit is not None:
                    assert hit >> j == a
                    assert (value(old, hit, x), value(new, hit, x)) == (y, z)
                    log['witnesses'] += 1
                log['systems'] += 1
    return dict(log)


def rebuild(old, new, table, literals, holes, stop):
    # Implicit gaps and literal exceptions are disjoint. Only the caller
    # retains the entire prefix for comparison.
    Q = 1 << old[0]
    spans = []
    lo = 0
    for p in sorted(set(literals) | holes):
        if lo < p:
            spans.append((lo, p))
        lo = p+1
    if lo < stop:
        spans.append((lo, stop))
    answers = {(coordinate(new, p), v): p for p, v in literals.items() if p not in holes}
    for (x, y), bit in table.items():
        for z in range(Q):
            key = ((x, z), bit)
            for lo, hi in spans:
                if key in answers:
                    break
                pos = find(old, new, lo, hi, x, y, z)
                if pos is not None:
                    answers[key] = pos
    return answers


def exclusions():
    rng = Random(34147)
    log = Counter()
    for q, n, group in product((2, 3), (5, 7), ('bit', 'row')):
        Q = 1 << q
        k = Q*Q
        g = 1 if group == 'bit' else Q

        def model():
            return q, n, rng.randrange(Q, 2*Q), bool(rng.getrandbits(1))

        for rep in range(90):
            old = model()
            new = model() if rep % 3 else old
            past = rng.randrange(1, (1 << n)//Q)*k
            raw = Q*rng.randrange(1, Q+1)
            stop = past+raw
            seed = {(x, y): rng.getrandbits(1) for x, y in product(range(Q), repeat=2)}
            word = [seed[coordinate(old, i)] for i in range(past)]
            word += [rng.getrandbits(1) for _ in range(raw)]
            # Always corrupt the very first observed block. Some new
            # exclusion sets discard it and some need its literal.
            changed = {0} | {rng.randrange(past//g) for _ in range(3)}
            for b in changed:
                for i in range(b*g, (b+1)*g):
                    word[i] ^= 1
            drop = {rng.randrange(stop//g) for _ in range(4)}
            if rep % 2:
                drop.add(0)
            holes = {p for p in range(stop) if p//g in drop}
            literals = {p: word[p] for p in range(stop) if p >= past or p//g in changed}
            table = {coordinate(old, p): word[p] for p in range(past) if p not in literals}
            got = rebuild(old, new, table, literals, holes, stop)
            truth = {(coordinate(new, p), word[p]) for p in range(stop) if p not in holes}
            assert set(got) == truth
            for key, p in got.items():
                assert p not in holes and 0 <= p < stop
                assert (coordinate(new, p), word[p]) == key
            log[group] += 1
            log['partial tails'] += raw < k
            log['two values'] += any((c, 1-v) in got for c, v in got)
            log['switched models'] += old != new
    return dict(log)


if __name__ == '__main__':
    print(tests())
    print(exclusions())
