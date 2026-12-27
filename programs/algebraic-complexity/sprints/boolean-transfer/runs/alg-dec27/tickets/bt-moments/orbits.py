"""Symmetric moment interpolation by small sets and their complements.
All counts in the support calculation are ordinary integers after XOR.
"""
from functools import cache
from itertools import combinations, product
from math import comb, prod


def simplex(m, h):
    if not m:
        yield ()
        return
    for t in range(h+1):
        for rest in simplex(m-1, h-t):
            yield (t,)+rest


def weight(q, i):
    return (i+1)//2 if i % 2 else q-i//2


def moment(q, e, w):
    return 0 if w <= e else comb(q-e-1, w-e-1) % 2


@cache
def triangular(q, h):
    assert q > h+1
    normalized = []
    for t in range(h+1):
        raw = weight(q, t)
        orbit = {raw}
        values = [moment(q, e, raw) for e in range(h+1)]
        for i, (old, f) in enumerate(normalized):
            if values[i]:
                orbit ^= old
                values = [a ^ b for a, b in zip(values, f)]
        assert not any(values[:t]) and values[t] == 1
        assert all(min(w, q-w) <= (t+1)//2 for w in orbit)
        normalized.append((orbit, values))
    return normalized


def increments(q, h, k):
    error = [int(i < k) for i in range(h+1)]
    used = {}
    for t, (orbit, vector) in enumerate(triangular(q, h)):
        if error[t]:
            assert not t or t >= k
            used[t] = orbit
            error = [x ^ y for x, y in zip(error, vector)]
    assert not any(error)
    return used


def joint(q, m, h, k):
    used = increments(q, h, k)
    out = set()

    def extend(path, left):
        if len(path) == m:
            out.symmetric_difference_update(product(*(used[i] for i in path)))
            return
        for i in used:
            if i <= left:
                extend(path+(i,), left-i)
    extend((), h)
    assert max(sum(min(w, q-w) for w in v) for v in out) <= (h+h//k)//2
    return out


def check(q, m, h, k, *, expand=False):
    orbits = joint(q, m, h, k)
    T = sum(prod(comb(q, w) for w in levels) for levels in orbits)
    for e in simplex(m, h):
        assert sum(prod(moment(q, t, w) for t, w in zip(e, levels))
                   for levels in orbits) % 2 == (max(e) < k)
    seen = 0
    if expand:
        # Explicitly list every joint setting. XOR over all subsets to get
        # every required label-specific moment without using orbit symmetry.
        answers = bytearray(1 << (q*m))
        for levels in orbits:
            for parts in product(*[combinations(range(q), w) for w in levels]):
                mask = sum(1 << (q*i+j) for i, s in enumerate(parts) for j in s)
                assert answers[mask] == 0
                answers[mask] = 1
        assert sum(answers) == T
        for bit in range(q*m):
            step = 1 << bit
            for b in range(0, len(answers), step*2):
                for j in range(b, b+step):
                    answers[j] ^= answers[j+step]
        for mask, val in enumerate(answers):
            if mask.bit_count() > m+h:
                continue
            sizes = [((mask >> (i*q)) & ((1 << q)-1)).bit_count() for i in range(m)]
            if all(sizes):
                assert val == (max(sizes) <= k)
                seen += 1
    return len(orbits), T, seen


def coefficients(f, degree):
    terms = set()
    for e in f:
        for u in product(*[(x, x+1) for x in e]):
            if sum(u) <= degree:
                terms.symmetric_difference_update((u,))
    return terms


def lines(m, k, h):
    free = [e for e in simplex(m, h) if max(e) < k and any(e)]
    count = 0
    for bits in range(1 << len(free)):
        f = {(0,)*m} | {e for i, e in enumerate(free) if bits >> i & 1}
        c = coefficients(f, h)
        assert (0,)*m in c
        assert max(map(max, c)) <= k
        for i in range(m):
            parity = set()
            for e in c:
                v = e[:i]+e[i+1:]
                if sum(v)+k <= h:
                    parity.symmetric_difference_update((v,))
            assert not parity
        assert max(map(sum, c)) >= min(m, h-k+1)
        count += 1
    return count


if __name__ == "__main__":
    for q in range(3, 39):
        for k in range(1, q):
            increments(q, q-2, k)
    print("local full-prefix tests:", sum(range(2, 38)))
    for case in [(2, 2, 3), (3, 2, 4), (2, 3, 4), (4, 2, 5)]:
        print("threshold profiles", case, lines(*case))
    for case in [(5, 2, 3, 2), (6, 2, 4, 2), (5, 3, 3, 2), (7, 2, 5, 3),
                 (6, 3, 4, 3), (8, 2, 5, 2)]:
        print("orbits, support, raw moments", case, check(*case, expand=True))
    q, m, h, k = 128, 8, 10, 3
    v = joint(q, m, h, k)
    T = sum(prod(comb(q, w) for w in l) for l in v)
    assert T < q**m
    print("orbit count, support, singleton cost:", len(v), T, q**m)
