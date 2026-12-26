"""Print complement multiples and check a formal identity in free symbols."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

from pairs import generator


def star(block, v):
    return tuple((v, w) for w in block if w != v)


def errors(block, u, v):
    """The defect in the two-copy step. Each record denotes c*word*Delta."""
    yield -1, (), (u, v)
    for k in block:
        s = star(block, k)
        yield 1, s+((k, u), (k, v)), (u, v)
        yield -1, s+((k, u), (u, v)), (k, v)
        yield -1, s+((k, v), (v, u)), (k, u)


def attach(rows, guard, sign=1):
    for c, word, pair in rows:
        yield c*sign, guard+word, pair


def sides(block):
    n = len(block)
    if n == 2:
        yield -1, (), block
        return
    if n <= 5:
        u, v, *s = block
        yield from errors(s, u, v)
        for i, j in ((u, v), (v, u)):
            yield from attach(sides((i, *s)), ((i, j),))
        return
    r, b = block[:n//2], block[n//2:]
    pivot, *s = r
    yield from sides(r)
    for i, j in product(b, r):
        yield 1, star(b, i)+star(r, j), (i, j)
    for i in b:
        guard = star(b, i)
        yield from attach(errors(s, i, pivot), guard)
        yield 1, guard, (i, pivot)
        for j in r:
            yield -1, guard+star(r, j), (i, pivot)
        guard += ((i, pivot),)
        yield from attach(sides((i, *s)), guard)
        yield from attach(sides(r), guard, -1)
    for j in r:
        yield from attach(sides((j, *b)), star(r, j))


def check(shared, n):
    block = tuple(range(n))
    poly = Counter({(): -1})

    def add(c, word):
        assert len(word) <= n
        assert len({frozenset(edge) for edge in word}) == len(word)
        # Tuple keeps multiplicity, including formally independent twins.
        poly[tuple(sorted(word))] += c

    for i in block:
        add(1, star(block, i))
    cost = n
    for c, word in shared(list(block)):
        add(c, word)
        cost += 1
    count = 0
    for c, word, (i, j) in sides(block):
        add(c, word+((i, j),))
        add(c, word+((j, i),))
        add(-c, word)
        count += 1
    assert set(poly.values()) == {0}
    assert 2*count <= 7*(cost-n)
    print(n, cost, count, cost+count)


if __name__ == "__main__":
    shared = generator(Path(sys.argv[1]))
    for n in range(3, 19):
        check(shared, n)
