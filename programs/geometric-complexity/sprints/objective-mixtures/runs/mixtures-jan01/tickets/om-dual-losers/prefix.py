"""Direct mask checks for prefix.md. No external graph or rounding procedure."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

from checks import dot, loss, mod_rank


def check(r, u, s):
    p, q = 0, 1
    k = 3*r
    T = list(range(2, k-u))
    U = set(range(k-u, k))
    pairs = list(combinations(range(k), 2))
    h = len(pairs) - 1 - u - comb(u, 2)
    L = r*(r-1)
    B = (r-1)*(r-2)
    unit = lambda v: tuple(v.get(e, 0) for e in pairs)
    pure = lambda a: tuple(int(i in a and j in a) for i, j in pairs)
    pin = {p, q}
    a, b = T[:2]
    C = set(T[:r-s])
    def stock():
        for row in combinations(range(k), r):
            mask = set(row)
            if mask & pin and len(mask & (pin | U)) <= 2:
                yield pure(mask)
    assert mod_rank(stock()) == h
    A = {p, a, b, *T[2:r-1]}
    D = {q, a, b, *T[r-1:2*r-4]}
    assert len(A) == len(D) == r and A & D == {a, b}
    normals = []
    for v in product(range(2), repeat=u):
        V = {i for i, bit in zip(sorted(U), v) if bit}
        W = V | pin
        normal = tuple(2-r*((i in W)+(j in W))+L*(i in W and j in W)
                       for i, j in pairs)
        normals.append((V, normal))
    # Only later directions are needed for this pivot check.
    axes = []
    for i, j in combinations([p, q]+T, 2):
        if (i, j) in {(a, b), (p, q)}:
            continue
        val = 2-r*(i in pin)
        axes.append(((i, j), unit({(i, j): 1, (p, q): F(-val, B)})))
    for i in sorted(U):
        for f in T:
            axes.append(((f, i), unit({(f, i): 1, (p, i): F(1, r-2), (p, q): F(-1, B)})))
        axes.append(((q, i), unit({(p, i): 1, (q, i): -1})))
    assert len(axes) == h-1
    assert all(dot(row, bvec) == 0 for _, row in axes for _, bvec in normals)
    assert mod_rank([v for _, v in normals]) == len(pairs)-h
    tails = []
    pivots = entries = ties = 0
    for tail in combinations(sorted(U), s):
        I = set(tail)
        z = F(r-s, r-2)
        E = unit({(p, q): z, **{(p, i): -z for i in I},
                  **{e: 1 for e in combinations(tail, 2)}})
        tails.append(tuple(x-y for x, y in zip(pure(C | I), E)))
        for V, bvec in normals:
            assert dot(E, bvec) == L*loss(0, 1, len(I & V)) == dot(pure(C | I), bvec)
            entries += 1
        # Normalized suffixes of an exact flag. The test ratio here is
        # only for checking pivots and is not a digit precision premise.
        suffix = E
        for pivot, row in reversed(axes):
            suffix = tuple(x+F(y, 32) for x, y in zip(row, suffix))
            assert abs(suffix[pairs.index(pivot)]) == max(map(abs, suffix)) == 1
            ties += sum(abs(x) == 1 for x in suffix) > 1
            pivots += 1
        assert suffix[pairs.index((a, b))] == 0
    # A full-rank normal matrix and the mask-span lower bound certify
    # every orthogonal tail difference belongs to that same span.
    assert all(dot(row, v) == 0 for row in tails for _, v in normals)
    print(f"r={r} u={u} s={s} dimension={h} pivots={pivots} ties={ties} entries={entries}")


if __name__ == "__main__":
    for params in [(4, 4, 2), (5, 5, 3), (6, 6, 3)]:
        check(*params)
