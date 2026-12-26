"""Exact controls for the signed selector projection and the full-board charge."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb


def without(seq, i):
    return seq[:i] + seq[i + 1 :]


def add_into(target, data, sign=1):
    for key, weight in data.items():
        target[key] += sign * weight
        if not target[key]:
            del target[key]


def drop(data, i):
    out = Counter()
    for key, weight in data.items():
        add_into(out, {without(key, i): weight})
    return out


def slice_at(data, i, value):
    return Counter({without(x, i): w for x, w in data.items() if x[i] == value})


def insert(data, i, value):
    return Counter({x[:i] + (value,) + x[i:]: w for x, w in data.items()})


def split_zero(data, length, pool):
    """Split a kernel element into pieces on at most twice the arity in holes."""
    work = data.copy()
    assert all(not drop(work, i) for i in range(length))
    while length and len(pool) > 2 * length:
        pivot = pool[-1]
        pool = pool[:-1]
        for i in range(length):
            part = slice_at(work, i, pivot)
            for small in split_zero(part, length - 1, pool):
                used = {z for x in small for z in x}
                spare = next(z for z in pool if z not in used)
                piece = insert(small, i, pivot)
                add_into(piece, insert(small, i, spare), -1)
                assert all(not drop(piece, j) for j in range(length))
                add_into(work, piece, -1)
                yield piece
        assert all(pivot not in x for x in work)
    if work:
        yield work


def fill(faces, pool):
    size = len(faces)
    assert len(pool) >= 2 * size - 1
    if size == 1:
        return Counter({(pool[0],): faces[0][()]}) if faces[0] else Counter()
    out = Counter()
    for j, hole in enumerate(pool):
        boundary = [slice_at(face, size - 2, hole) for face in faces[:-1]]
        add_into(out, insert(fill(boundary, without(pool, j)), size - 1, hole))
    residual = faces[-1].copy()
    add_into(residual, drop(out, size - 1), -1)
    for part in split_zero(residual, size - 1, pool):
        used = {z for x in part for z in x}
        assert len(used) <= 2 * (size - 1)
        spare = next(z for z in pool if z not in used)
        add_into(out, insert(part, size - 1, spare))
    assert all(len(x) == len(set(x)) == size for x in out)
    assert all(drop(out, i) == f for i, f in enumerate(faces))
    return out


def controls(h, t):
    locals_ = {(): Counter({(): 1})}
    extension = Counter()
    for k in range(t + 1):
        for labels in combinations(range(h), k):
            if k:
                faces = [locals_[without(labels, i)] for i in range(k)]
                locals_[labels] = fill(faces, tuple(range(2 * t - 1)))
            weight = (-1) ** (t - k) * comb(h - k - 1, t - k)
            for values, w in locals_[labels].items():
                assignment = [0] * h
                for i, a in zip(labels, values, strict=True):
                    assignment[i] = a
                add_into(extension, {tuple(assignment): w * weight})
    for labels, expected in locals_.items():
        observed = Counter()
        for x, w in extension.items():
            add_into(observed, {tuple(x[i] for i in labels): w})
        assert observed == expected and sum(observed.values()) == 1
    print(h, t, len(locals_), len(extension), sum(map(abs, extension.values())))


def charge(n):
    """Canonical literal sets after dropping contradictions and merging."""
    rows, holes = range(2 * n), range(n)
    terms = Counter()
    for k in range(n + 1):
        for subset in combinations(holes, k):
            cost = Fraction((-1) ** k, n * comb(n + k, k))
            excluded = {(i, j) for i in rows for j in subset}
            for i in rows:
                add_into(
                    terms, {((), frozenset(excluded | {(i, j) for j in holes})): cost}
                )
            lines = [[(i, j) for i in rows] for j in holes] + [
                [(i, j) for j in holes] for i in rows
            ]
            for line in lines:
                for a, b in combinations(range(len(line)), 2):
                    pos = (line[a], line[b])
                    if not excluded.intersection(pos):
                        sign = 1 if len(line) == 2 * n else -1
                        add_into(
                            terms,
                            {(pos, frozenset(excluded.union(line[:a]))): cost * sign},
                        )
    atom = Fraction(comb(2 * n - 2, n - 1), 4 ** (n - 1))
    ratio = sum(map(abs, terms.values())) * atom / n**2
    assert ratio == (3 - atom) / 2 + (Fraction(2 * n, 2 * n - 1) + atom) / n**2
    print(n, len(terms), ratio)


if __name__ == "__main__":
    for pair in [(4, 2), (6, 3), (8, 4)]:
        controls(*pair)
    for holes in range(2, 6):
        charge(holes)
