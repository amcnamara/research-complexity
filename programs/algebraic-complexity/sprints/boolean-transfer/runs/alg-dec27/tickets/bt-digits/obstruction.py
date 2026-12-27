"""Finite checks of obstruction.md. The large-n estimates are analytic."""
from collections import defaultdict
from itertools import combinations, product
from random import Random

from radix import basis, contract, decompose, rows


def rank(F, left):
    table = defaultdict(set)
    for monomial in F:
        table[monomial & left].add(tuple(sorted(monomial - left)))
    return len(basis(table)[0])


def matched_example():
    # Three pools with three rows each. H has rows (1,1) and (1,0).
    n = 3
    F = set()
    for k in range(3):
        X, Y, Z = k, (k+1) % 3, (k+2) % 3
        for a, j in product(range(n), range(2)):
            for indices in combinations(range(n), 2):
                for labels in product(((0, 0), (0, 1), (1, 0)), repeat=2):
                    mon = {(Z, a, j)}
                    for i, (u, v) in zip(indices, labels):
                        mon.update(((X, i, u), (Y, (i+a) % n, v)))
                    key = frozenset(mon)
                    assert len(key) == 5 and key not in F
                    F.add(key)
    variables = sorted(set().union(*F))
    assert len(variables) == 18 and len(F) == 486
    forced = 0
    for k in range(3):
        X, Y, Z = k, (k+1) % 3, (k+2) % 3
        for a, j in product(range(n), range(2)):
            for indices in combinations(range(n), 2):
                left = {(X, i, u) for i in indices for u in range(2)}
                right = {(Y, (i+a) % n, v) for i in indices for v in range(2)}
                keep = left | right | {(Z, a, j)}
                restricted = {m for m in F if m <= keep}
                assert len(restricted) == 9 and rank(restricted, left) == 4
                forced += 1
    rng = Random(226)
    minima = []
    for deleted in (0, 1, 2):
        ranks = []
        for _ in range(100):
            rng.shuffle(variables)
            U = set(variables[deleted:])
            left = set(variables[deleted:deleted+len(U)//2])
            ranks.append(rank({m for m in F if m <= U}, left))
        minima.append(min(ranks))
    print("isolated tensor products", forced, "sample minima with 0,1,2 deletions", minima)


def jump():
    # All three-way placements of six variables on the old, moving and new sides.
    n, D, b = 6, 2, 3
    zero = (0,)*n
    G = {tuple(int(k == i or k == j) for k in range(n))
         for i in range(3) for j in (3+i, 3+(i+1) % 3)}
    A = {tuple(e << (b-1) for e in m) for m in G}
    square = {tuple(2*e for e in m) for m in A}
    count = 0
    for positions in product((b-1, b, b+1), repeat=n):
        U = {i for i, a in enumerate(positions) if a == b}
        GU = {m for m in G if all(i in U or x == 0 for i, x in enumerate(m))}
        if not GU:
            continue
        q = tuple(2**a for a in positions)
        top = rows(square ^ A, q)
        assert GU <= top[zero] and all(not (GU & row) for r, row in top.items() if r != zero)
        for test in (top, dict(reversed(list(top.items())))):
            assert zero in basis(test)[0]
        data = []
        for source in (A, A ^ {zero}):
            part = rows(source, q)
            keys, scalars = decompose(part)
            one = next(r for r, row in part.items() if row == {zero})
            coords = next(j for j, table in enumerate(scalars) if one in table)
            assert len(keys) == len(scalars)
            data.append(scalars[coords])
        true = contract(data[0], data[1], q, zero)
        assert {m for m in true if sum(m) == D} == GU
        count += 1
    print("mixed placements with a surviving monomial", count)


if __name__ == "__main__":
    matched_example()
    jump()
