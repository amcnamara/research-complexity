"""Distinguish the initialized full-lap identity from the actual cyclic rule."""
from itertools import product


def scan(w, c):
    y = []
    for a in w:
        b = (a-c) % 4
        if b:
            c = int(b == 2)
        y.append(b)
    return tuple(y), c


def number(w, d=(0, 3, -2, 1)):
    return sum(d[a] * (4**i) for i, a in enumerate(w))


def components(n):
    N = 4**n
    trans = {}
    for w in product(range(4), repeat=n):
        b, c0 = scan(w, 0)
        a, c1 = scan(w, 1)
        base = number(w, (0, 3, 2, 1))
        assert number(b)+N*c0 == base
        assert number(a)+N*c1 == base+1
        assert b not in trans
        trans[b] = a
        if not any(w):
            continue
        flag = next(x for x in reversed(w) if x) == 2
        y = scan(w, flag)[0]
        step = 4*number(w, (0, 0, 1, 0))+flag
        assert (number(y)-number(w)-step) % N == 0
    v = (0,)*n
    for i in range(N):
        assert number(v) % N == i
        v = trans[v]
    assert v == (0,)*n

    # The permutation completed by restoring the deleted edge.
    z = (0,)*(n-1)
    w = z+(2,)
    steps = 1
    while w != (2,)+z:
        p = next(x for x in reversed(w[1:]) if x)
        w = w[1:]+((w[0]-(p == 2)) % 4,)
        steps += 1
    print(n, N, steps)


if __name__ == "__main__":
    for n in range(2, 9):
        components(n)
