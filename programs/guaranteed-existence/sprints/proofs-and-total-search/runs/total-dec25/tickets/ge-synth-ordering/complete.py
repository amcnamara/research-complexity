"""Formal side equations for direct insertion and sequential blocks."""
from collections import Counter
from itertools import product
from functools import cache

from chunks import counts, expansion, rec, schedule
from formal import attach, sides, star


def cross(b, r, sign=1):
    for i, j in product(b, r):
        yield sign, star(b, i)+star(r, j), (i, j)


def fd(v):
    # Corrections to the expansion of F(v).
    n = len(v)
    if n == 1:
        return
    if n <= 3:
        yield from sides(v)
        return
    r, b = v[:n//2], v[n//2:]
    yield from fd(r)
    yield from cross(b, r)
    for i in b:
        yield from attach(change(r, i), star(b, i))
    for j in r:
        yield from attach(fd((j,)+b), star(r, j))


def change(old, x):
    # Corrections to the expansion of F(old+x)-F(old).
    n = len(old)+1
    if n == 3:
        yield from fd((x,)+old)
        yield 1, (), old
        return
    r, a = old[:n//2], old[n//2:]
    b = (x,)+a
    yield from cross(b, r)
    yield from cross(a, r, -1)
    yield from attach(change(r, x), star(b, x))
    for i in a:
        guard = star(a, i)
        yield from attach(change(r, i), guard+((x, i),), -1)
        # Delta_ix times s_i(a) times the unexpanded difference on r.
        for j in r:
            yield 1, guard+star(r, j), (i, x)
        for j in r+(i,):
            yield -1, guard+star(r+(i,), j), (i, x)
    for j in r:
        yield from attach(change((j,)+a, x), star(r, j))


def side_words(sizes):
    parts, start = [], 0
    for size in sizes:
        parts.append(tuple(range(start, start+size)))
        start += size
    for j in range(len(parts)+1):
        for roots in product(*parts[:j]):
            guard = tuple(e for v, i in zip(parts, roots) for e in star(v, i))
            if j < len(parts):
                yield from attach(fd(parts[j]), guard)
                continue
            yield from attach(fd(roots), guard)
            for i in roots:
                word = guard+star(roots, i)
                for v, root in zip(parts, roots):
                    if i != root:
                        for u in v:
                            if u != root:
                                yield -1, word, (i, u)
                                word += ((i, u),)


@cache
def side_counts(n):
    if n <= 2:
        return int(n == 2), 0
    if n == 3:
        return 6, 7
    a, b = (n+1)//2, n//2
    h = side_counts(b)[0]
    u = side_counts(b+1)[1]
    f, v = side_counts(a+1)
    return h+a*u+b*f+a*b, a*u+b*v+(2*a-1)*b+(a-1)*(2*b+1)


def check(sizes):
    k, n = len(sizes), sum(sizes)
    residual = Counter({(): -1})
    degree = n if k == 1 else 2*n
    cost, side = 0, 0

    def add(c, word):
        assert abs(c) == 1 and len(word) <= degree
        assert len({frozenset(e) for e in word}) == len(word)
        residual[tuple(sorted(word))] += c

    for c, word in expansion(sizes):
        add(c, word)
        cost += 1
    for c, word, (i, j) in side_words(sizes):
        add(c, word+((i, j),))
        add(c, word+((j, i),))
        add(-c, word)
        side += 1
    assert not any(residual.values())
    expected, prefix = 0, 1
    for a in sizes:
        expected += prefix*side_counts(a)[0]
        prefix *= a
    expected += prefix*(side_counts(k)[0]+k*(n-k+1)-n)
    assert side == expected <= 10*cost and cost == counts(sizes)
    print(sizes, cost, side)


if __name__ == "__main__":
    for m in range(3, 501):
        h, g = side_counts(m)
        p, q, u, v = rec["counts"](m)
        assert h+4*m <= 10*(p+q) and g+4*m <= 10*(u+v)
    for m in range(3, 17):
        check([m])
    for split in ([1, 2], [2, 2], [4, 1, 1], [2]*5, [3, 1, 2, 1, 2, 1],
                  [1]*8, [7, 2, 3], schedule(16), schedule(20)):
        check(split)
