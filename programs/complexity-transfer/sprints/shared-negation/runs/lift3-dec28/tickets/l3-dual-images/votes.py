"""One image update on two real bits, one auxiliary bit and seven label maps.

Stress the location of the votes, allowing arbitrary incomplete inputs
at wrong indices. Bad-map contributions are clamped adversarially.
"""
from collections import Counter
from functools import lru_cache
from itertools import product

from transform import read, emit

# The key map drops the leading bit after clearing it with the kernel word.
H = range(1, 8)
E = (0, 1, 2)
NAMES = (0, 1, 2, 4)
C = (0, 5, 6, 3)
stats = Counter()


def key(h, x):
    pivot = 1 << (h.bit_length()-1)
    y = x ^ (h if x & pivot else 0)
    return (y & (pivot-1)) | ((y >> 1) & -pivot)


def fiber(W, r, j, R):
    return frozenset(y + 4*z for y in W for z in (0, 1)
                     if (C[y] ^ (j*z) ^ R) % (1 << r) == 0)


@lru_cache(None)
def plus(h, a, b):
    # At a reliable old map compute the three coordinate projections
    # by the actual Boolean operations, then decode all complete rows.
    def image(S, i):
        return sum(1 << (key(h, x) + 4*((x >> i) & 1)) for x in S)
    pairs = {x ^ y for x in a for y in b}
    assert len({key(h, x) for x in pairs}) == len(pairs)
    out = set(range(8))
    for i in range(3):
        A, B = read(image(a, i), 3), read(image(b, i), 3)
        flags = emit(tuple((s and u or t and v, s and v or t and u)
                           for (s, t), (u, v) in zip(A, B)))
        out = {x for x in out if key(h, x) + 4*((x >> i) & 1) in flags}
    assert pairs <= out
    stats["affine additions"] += 1
    return frozenset(out)


@lru_cache(None)
def record(h, x):
    base = 7*key(h, x)
    return frozenset([base] + [base+1+2*i+((x >> i) & 1) for i in range(3)])


def encode(h, xs):
    return frozenset().union(*(record(h, x) for x in xs))


def vote(rows):
    assert len(rows) == 7
    return frozenset(i for i, count in Counter(i for row in rows for i in row).items()
                     if count >= 4)


def step(W, r, A, exact, high):
    Y = W | {x ^ A for x in W}
    bad = frozenset(range(28)) if high else frozenset()
    votes = {}
    for k in E:
        old = fiber(W, r, k, 0)
        assert len(old) <= 4
        routed = {}
        for h in H:
            if h in old:
                continue
            tab = {R: fiber(W, r, k, R) for R in NAMES}
            if not exact:
                # Different surviving subsets for different good old maps.
                tab = {R: frozenset(x for x in row if (x+R*h+h) % 3)
                       for R, row in tab.items()}
            for j, lam, c in product(E, range(2), range(2)):
                Q = C[A*lam] ^ j*c
                shared = tab[0]
                for R in NAMES[1:]:
                    if Q & R:
                        shared = plus(h, shared, tab[R])
                for R in NAMES:
                    for x in plus(h, shared, tab[R]):
                        assert x in fiber(W, r, k, R ^ Q)
                        if x < 4 and not ((C[x] ^ Q ^ R) & (1 << r)):
                            routed.setdefault((j, R, h), set()).add((x ^ (lam*A))+4*c)
        for j, R, dest in product(E, NAMES, H):
            new = fiber(Y, r+1, j, 0)
            assert len(new) <= 4
            if dest in new:
                votes[j, R, dest] = bad
                continue
            stats["old unreliable now reliable"] += dest in old
            choices = [bad if h in old else encode(dest, routed.get((j, R, h), ()))
                       for h in H]
            t = vote(choices)
            assert t <= encode(dest, fiber(Y, r+1, j, R))
            z = j, R, dest
            votes[z] = votes.get(z, frozenset()) | t

    for (j, R, h), output in votes.items():
        if h in fiber(Y, r+1, j, 0):
            continue
        target = encode(h, fiber(Y, r+1, j, R))
        assert output <= target
        stats["reliable destinations"] += 1
        stats["strict underfill"] += output != target
        if exact and any(all(fiber(W, r, k, R) for R in NAMES) for k in E):
            assert output == target
            stats["exact destinations"] += 1
    guard = any(all(sum(bool(votes[j, R, h] & {0, 7, 14, 21}) for h in H) >= 4
                    for R in NAMES) for j in E)
    if guard:
        assert r+1 <= len(Y).bit_length()
    if exact and r == len(W).bit_length()-1 and A not in W:
        assert guard
        stats["true increments"] += 1


if __name__ == "__main__":
    spaces = [{0}, {0, 1}, {0, 2}, {0, 3}, set(range(4))]
    for args in product(spaces, range(3), range(4), (False, True), (False, True)):
        if len(args[0]) <= 2 << args[1]:
            step(*args)
    # Each list covers one unit, but none covers both.
    hits = {(j, R): bool(fiber({0}, 2, j, R)) for j in E for R in (1, 2)}
    assert all(any(hits[j, R] for j in E) for R in (1, 2))
    assert not any(all(hits[j, R] for R in (1, 2)) for j in E)
    for name, count in sorted(stats.items()):
        assert count
        print(name, count)
