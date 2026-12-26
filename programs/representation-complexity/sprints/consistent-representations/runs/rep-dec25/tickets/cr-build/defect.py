"""Exact checks of the rank estimates, signs, and the reachable-only control."""
from fractions import Fraction
from itertools import combinations, product
from math import prod

from lift import eye, kron, mm, transpose


def add(a, b, sign=1):
    return [[x + sign*y for x, y in zip(r, s, strict=True)]
            for r, s in zip(a, b, strict=True)]


def rank(a):
    basis = {}
    for row in a:
        r = list(map(Fraction, row))
        for i in range(len(row)):
            if r[i]:
                if i not in basis:
                    basis[i] = [x / r[i] for x in r]
                    break
                r = [x - r[i]*y for x, y in zip(r, basis[i])]
    return len(basis)


def frames(t):
    out = [eye(1 << t)]
    for i in range(t):
        out.append(kron(kron(eye(1 << i), [[0, 1], [-1, 0]]),
                        eye(1 << (t-i-1))))
        # Z (not I) on preceding bits.
        for j, row in enumerate(out[-1]):
            if (j >> (t-i)).bit_count() % 2:
                out[-1][j] = [-a for a in row]
    return out


def rectangular(t):
    f = frames(t)
    b = len(f[0])
    checked = tight = 0
    for c in range(b):
        # Complete a restricted isometry with deliberately perturbed columns.
        orth = []
        for j, u in enumerate(f):
            a = b-c
            v = [row[:a] + (row[a:][::-1] if j % 2 else row[a:])
                 for row in u]
            orth.append(v)
            assert mm(transpose(v), v) == eye(b)
        for x, y in combinations(orth, 2):
            cross = add(mm(transpose(x), y), mm(transpose(y), x))
            assert not any(any(row[:a]) for row in cross[:a])
            assert rank(cross) <= 2*c
        letters = orth[1:]
        for x, y in combinations(letters, 2):
            assert rank(add(mm(x, y), mm(y, x))) <= 6*c
        signs = set()
        for subset in product((0, 1), repeat=t):
            word = eye(b)
            for bit, x in zip(subset, letters):
                if bit:
                    word = mm(word, x)
            signature = tuple((-1)**(sum(subset)-bit) for bit in subset)
            signs.add(signature)
            for s, x in zip(signature, letters):
                v = mm(mm(x, word), transpose(x))
                r = rank(add(v, word, -s))
                assert r <= 6*c*sum(subset)
                inner = sum(i*j for u, w in zip(v, word) for i, j in zip(u, w))
                assert s*inner >= b-2*r
                checked += 1
                tight += (c > 0 and r > 0 and s*inner == b-2*r)
        assert len(signs) == 1 << t
    return checked, tight


def reachable():
    j = [[0, 1], [-1, 0]]
    f = [kron(x, y) for x in (eye(2), j) for y in (eye(2), j)]
    d = len(f[0])
    defect = add(f[3], transpose(f[3]))
    assert rank(defect) == d
    # Products span all four coordinates, but their outer products miss a form.
    uu = list(product((-1, 0, 1), repeat=2))
    tests = 0
    for x, y in product(uu, repeat=2):
        u = [a*b for a in x for b in y]
        cols = [[sum(a*b for a, b in zip(row, u)) for row in g] for g in f]
        p = sum(a*a for a in u)
        assert mm(cols, transpose(cols)) == eye(d, p)
        for z in product((0, 1), repeat=d):
            out = mm([z], cols)[0]
            assert sum(a*a for a in out) == p*sum(z)
            tests += 1
    bad = [1, 0, 0, 1]
    assert mm(mm([bad], defect), transpose([bad]))[0][0] != 0
    return tests


def moment():
    # Conjugation on b by b matrices, tested at even powers 2, 4 and 6.
    fs = frames(2)[1:]
    ops = [kron(x, x) for x in fs]
    d = len(ops[0])
    traces = [0]*3
    for signs in product((-1, 1), repeat=2):
        a = add(add(eye(d, 0), ops[0], signs[0]), ops[1], signs[1])
        w = mm(a, a)
        u = eye(d)
        for i in range(3):
            u = mm(u, w)
            traces[i] += sum(row[j] for j, row in enumerate(u))
    for i, tr in enumerate(traces, 1):
        assert tr <= 4*d*prod(range(1, 2*i, 2))*(2**i)
    return traces


if __name__ == "__main__":
    print("word tests and nonzero tight trace estimates", rectangular(2), rectangular(4))
    print("reachable products", reachable(), "even trace sums", moment())
