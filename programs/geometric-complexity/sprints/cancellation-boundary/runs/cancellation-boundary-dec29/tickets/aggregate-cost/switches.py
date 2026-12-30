"""Exact independent switches in the supplied dictionary. No search over the mixed hull."""
from itertools import product, permutations
from pathlib import Path
import sys

# Pinned at e1b104c1b15018cc140d137882fe678b277cfa63.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lift-invariance"))
from dictionary import assignment, setup


def cell(s):
    tag, r, k = s
    if tag == "s":
        k = max(k, 1)-1
        k += int(k >= r)
    return tuple(sorted((r, k)))


def exits(bits, flags):
    m = len(bits)
    p = {j: ((j-m)//3+1) % m for j in range(m, 11*m//2)}
    for i, bit in enumerate(flags):
        j = m+3*i+2
        alt = i-1 if i else 2
        p[j], p[j+1] = (i, alt) if bit else (alt, i)
    return p


def fields(x, singles, pairs):
    return tuple(x[s] for s in singles) + tuple(x[a] ^ x[b] for a, b in pairs)


def switches(m):
    n = 11*m//2
    singles, pairs, keep = setup(n, m)
    zeros = (0,)*m
    bits = tuple(i % 2 for i in range(m))
    base = assignment(n, bits, exits(bits, zeros))
    old = fields(base, singles, pairs)
    controls = sum(old)
    patches = set()
    touched = set()
    for i in range(m):
        flags = tuple(int(i == j) for j in range(m))
        other = assignment(n, bits, exits(bits, flags))
        changed = {s for s in singles if base[s] != other[s]}
        sites = {cell(s) for s in changed}
        alt = i-1 if i else 2
        col = m+3*i+2
        assert sites == {(v, j) for v in range(min(i, alt), max(i, alt)+1)
                         for j in (col, col+1)}
        assert not sites & patches
        patches |= sites
        assert len(changed) <= 8
        assert all(sum(base[s] for s in changed if cell(s)[0] == v) ==
                   sum(other[s] for s in changed if cell(s)[0] == v)
                   for v in {s[0] for s in sites})
        new = fields(other, singles, pairs)
        assert sum(new) == controls
        needed = {j for j, (x, y) in enumerate(zip(old, new, strict=True)) if x != y}
        assert not needed & touched and len(needed) <= 48
        touched |= needed
    print(m, "switches,", len(patches), "cells,", len(touched), "changed readings")
    if m != 4:
        return
    # Exhaustive check of all two-port coordinates on this subfamily.
    def observations(vec):
        x, y = vec[:m], vec[m:]
        values = assignment(n, x, exits(x, y))
        aggregate = sum(values[a]*values[b] for a, b in set(keep[1])-set(keep[0]))
        assert aggregate == sum(a*b for a, b in zip(x, y, strict=True))
        old_score = fields(values, singles, keep[0])
        assert not any(values[a]*values[b] for a, b in keep[0] if a[1] < m <= b[1])
        full = fields(values, singles, pairs)
        # 1+120C is the order of the selected aggregate meridian.
        C = sum(a ^ b for a, b in zip(x, y, strict=True))
        assert 120*sum(vec) + 1 - (1+120*C) == 240*aggregate
        return old_score, full
    zero, _ = observations(zeros*2)
    units = [observations(tuple(int(i == j) for j in range(2*m)))[0] for i in range(2*m)]
    all_values = {v: observations(v) for v in product((0, 1), repeat=2*m)}
    for v, (data, full) in all_values.items():
        one, _ = v[:m], v[m:]
        assert sum(full) == sum(all_values[one+zeros][1])
        assert all(z + sum(v[j]*(a[j]-z) for j in range(2*m)) == y
                   for z, a, y in zip(zero, zip(*units), data, strict=True))
    print(len(all_values), "complete switch states,", len(zero), "old coordinates all affine")


def matching():
    triples = {tuple(int(i == j) for i, j in enumerate(p))
               for p in permutations(range(3)) if p[0] != 1}
    assert triples == {(x, y, x*y) for x, y in product((0, 1), repeat=2)}


def padded(m):
    n, h = 11*m//2, m//2
    # For the order-only lower bound, m centers range independently from 1 to m.
    vals = []
    for t in (0, m-1):
        for k in range(2):
            x = (k,)*h + (1-k,)*h
            p = {j: ((j-m)//3+1) % m if j < 4*m else t for j in range(m, n)}
            for i in range(h):
                p[m+3*i+2], p[4*m+i] = ((i, h+i) if k else (h+i, i))
            vals.append(sum(assignment(n, x, p).values()))
    assert vals[0] == vals[1] and vals[2] == vals[3] and vals[0]-vals[2] == m*(m-1)


if __name__ == "__main__":
    assert __debug__
    for m in (4, 8, 12, 16):
        switches(m)
        padded(m)
    matching()
