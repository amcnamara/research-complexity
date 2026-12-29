"""Small independent controls for equality paths, counts, and vector freezing."""
from functools import cache
from itertools import product
from random import Random

K = 12
M = 1 << K
N = 6*K + 24
T = (N-6*K)*3
ALL = range(16)
both = (0, 3)
ends = ((0,), (1,), (0, 1))
other = ((0,), (2,), (0, 2))


def dim(points):
    basis = {}
    a = next(iter(points))
    for p in points:
        p ^= a
        while p:
            e = p.bit_length()
            if e in basis:
                p ^= basis[e]
            else:
                basis[e] = p
                break
    return len(basis)


@cache
def rank(u, v):
    # Square of the N-cycle. Slots +1,-1,+2,-2. Groups are consecutive
    # pairs with one internal edge. Pack the other six boundary bits.
    pts = {(x >> 1) + (y & 1)*8 + (y >> 2)*16 for x in u for y in v
           if (x & 1) == ((y >> 1) & 1)}
    return dim(pts)


@cache
def path(a, b):
    return (ends[a], both, both, both, both, other[b])


def edge_value(x, y, bit, first, marked):
    # Offset path from physical charge 0 to marked endpoint. Unit slopes
    # along five path edges. All other tables are zero.
    i, j = sorted((x, y))
    return (j == i+1) and ((i < marked) ^ (bit and first <= i < first+5))


@cache
def column(i, right):
    f = 6*i
    mark = f + 5*right
    return [frozenset(t for t in ALL if sum(
        edge_value(x, (x+d) % N, (t >> j) & 1, f, mark)
        for j, d in enumerate((1, -1, 2, -2))) % 2 == int(x == 0))
        for x in range(N)]


@cache
def padding(r):
    out = []
    for i in range(N-6*K):
        ext = (0, 2, 3) if i % 2 else (1, 2, 3)
        fixed = [j for k, j in enumerate(ext) if 3*i+k >= r]
        out.append(tuple(t for t in ALL if all(not ((t >> j) & 1) for j in fixed)))
    return tuple(out)


def signs(a, b, r):
    # 2 denotes permitting either endpoint bit. Use the same fixed
    # right endpoints on both words in the count test.
    pos = sum((path(i, i) for i in a), ()) + padding(r)
    neg = sum((path(j, i) for j, i in zip(b, a)), ()) + padding(r)
    for i, x in enumerate(a):
        t = x % 2
        row = (t, 3*t, 3*t, 3*t, 3*t, 2*t)
        assert all(z in w for z, w in zip(row, pos[6*i:]))
    assert all(0 in w for w in pos[6*K:])
    j = next(i for i in range(K) if a[i] != b[i])
    assert all(set(w) <= c for w, c in zip(neg, column(j, a[j])))

    def total(word):
        return sum(rank(u, v) for u, v in zip(word[::2], word[1::2]))

    assert total(pos) == total(neg)
    return total(pos)


def bits(x):
    return tuple((x >> i) & 1 for i in range(K))


def read(flag, a, r):
    # At each first endpoint a flag is OR of two products, one
    # endpoint tuple AND one increasing padding bit (or a constant).
    lo, hi = flag
    return int((a != 1 and r >= lo) or (a != 0 and r >= hi))


def count_check(flags):
    singletons = set()
    tmp = []
    for r in range(T+1):
        context = tuple(tuple(sum(read(f, x, r) for f in group)
                              for x in (0, 1)) for group in flags)
        if not tmp or context != tmp[-1]:
            sums = [0]
            for z, o in context:
                sums = [x+z for x in sums] + [x+o for x in sums]
            hist = {}
            for i, s in enumerate(sums):
                hist.setdefault(s, []).append(i)
            singletons.update(ids[0] for ids in hist.values() if len(ids) == 1)
        tmp.append(context)
    assert len(set(tmp)) <= 4*K+1
    assert len(singletons) <= (4*K+1)*(2*K+1) < M
    x = next(i for i in range(M) if i not in singletons)
    a = bits(x)
    levels = []
    for r, table in enumerate(tmp):
        def score(w):
            return sum(p[t] for p, t in zip(table, w))
        b = next(z for i in range(M) if i != x and score(z := bits(i)) == score(a))
        levels.append((signs(a, b, r), score(a)))
    assert all(j == i+1 and u <= v for (i, u), (j, v) in zip(levels, levels[1:]))
    return len(set(tmp)), len(singletons)


def vector_check(flags):
    # One flag per path except the last, so K exceeds the change budget.
    def obs(w, r):
        return tuple(read(f, a, r) for f, a in zip(flags, w))
    top = [2]*K
    u = T+1
    seen = []
    for i in range(K):
        goal = obs(top, u-1)
        choice = [top.copy(), top.copy()]
        choice[0][i], choice[1][i] = 0, 1
        left = u
        while left and all(obs(w, left-1) == goal for w in choice):
            left -= 1
        j = 0 if not left else next(j for j in range(2)
                                    if obs(choice[j], left-1) != goal)
        a, b = choice[j], choice[1-j]
        for r in reversed(range(left, u)):
            assert obs(a, r) == obs(b, r) == goal
            seen.append((signs(a, b, r), goal))
        if not left:
            break
        u, top = left, a
    assert len(seen) == T+1
    assert all(i > j and all(x >= y for x, y in zip(o, p))
               for (i, o), (j, p) in zip(seen, seen[1:]))
    return i+1


if __name__ == '__main__':
    rng = Random(437)
    samples = [[[(rng.randrange(T+2), rng.randrange(T+2))
                 for _ in range(2)] for _ in range(K)] for _ in range(40)]
    # A first regime with an actual singleton fiber.
    samples.append([[(0, T+1), (T+1, T+1)]]*K)
    rows = [count_check(a) for a in samples]
    stages = [vector_check([g[0] for g in a[:-1]]) for a in samples]
    print("paths", K, "pairs per test", (T+1)*len(rows))
    print("regimes", sum(x for x, _ in rows), "worst singleton union", max(y for _, y in rows))
    print("vector stages", sum(stages), "maximum", max(stages))
