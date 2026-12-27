"""Exact finite incidence, sampling and message checks. No inputs."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import isqrt, prod


def subsets(items):
    items = tuple(items)
    for n in range(len(items) + 1):
        for part in combinations(items, n):
            yield frozenset(part)


def blocks(rows, order):
    seen = frozenset()
    for j in order:
        new = rows[j] - seen
        if new:
            yield new
        seen |= rows[j]


def progress():
    # A list of suppliers is triangular exactly when each adds a question.
    # Permuting all suppliers also tests shorter lists via their prefixes.
    small = tuple(subsets(range(3)))
    count = 0
    for rows in product(small, repeat=3):
        if not any(rows):
            continue
        ranks = {F0: max(len(tuple(blocks(rows, order))) for order in permutations(F0))
                 for F0 in small}
        for order in permutations(range(3)):
            pieces = tuple(blocks(rows, order))
            for E in subsets(frozenset.union(*rows)):
                touched = sum(bool(b & E) for b in pieces)
                for G in small:
                    if not any(rows[j] & E for j in G):
                        assert ranks[G] + touched <= ranks[small[-1]]
                        count += 1
    print("progress inequalities", count)


def sampling():
    # Three tags, two positions per tag. An absent tag has two elementary
    # outcomes, each specific position has one. The product has size 4^3.
    I = range(6)
    tags = range(3)
    draws = [frozenset(2*j + val for j, val in enumerate(a) if val < 2)
             for a in product(range(4), repeat=3)]
    tested = 0
    for T, G in product(subsets(I), repeat=2):
        avoid = [A for A in draws if not A & T]
        sizes = [frozenset((2*j, 2*j+1)) for j in tags]
        lhs = F(len(avoid), len(draws))
        assert lhs == prod(1 - F(len(S & T), 4) for S in sizes)
        cond = F(sum(not A & G for A in avoid), len(avoid))
        assert cond == prod(1 - F(len(S & (G - T)), 4 - len(S & T)) for S in sizes)
        tested += 1
    print("avoidance and conditional miss probabilities", tested)


def tagged():
    # A small deterministic witness, independent of the large-parameter
    # estimates. Each support contains exactly one of the two positions
    # of each tag. Positions are numbered from zero.
    I = range(6)
    sets = [frozenset(2*j + a[j] for j in range(3))
            for a in product(range(2), repeat=3)]
    rows = [frozenset(j for j, A in enumerate(sets) if i in A) for i in I]
    rank = max(len(tuple(blocks(rows, order))) for order in permutations(I))
    assert rank == 4
    Gs = [G for G in subsets(I) if len(G) >= 4]
    Ts = [T for T in subsets(I) if len(T) <= 1]
    for G, T in product(Gs, Ts):
        assert any(G & S and not T & S for S in sets)

    # Affine words at the first six residues modulo seven.
    words = [tuple((a*i+b) % 7 for i in I) for a, b in product(range(7), repeat=2)]
    assert len(set(words)) == 49
    # One bit from the supplier, two rows. Every two-cell partition
    # has a projection of size at least four by the stronger strict test.
    assert 6**2 > 2*4**2
    # All tag-entry pairs fit into five bits. The uncompressed pair does not.
    assert 3*7 <= 2**5 < 6*7
    separate, collisions = 0, 0
    for S in sets:
        lookup = {i // 2: i for i in S}
        assert len(lookup) == len(S)
        for V, H in product(words, repeat=2):
            if V == H or all(V[i] != H[i] for i in S):
                for i in S:
                    label = 7*(i // 2) + V[i]
                    tag, entry = divmod(label, 7)
                    assert (entry == H[lookup[tag]]) == (V == H)
                    separate += 1
    for V, W in combinations(words, 2):
        agree = frozenset(i for i in I if V[i] == W[i])
        assert len(agree) <= 1
        for G in Gs:
            # Compare both to V at one common question, using one supplier
            # entry in G. The two required answers are opposite.
            assert any(S & G and all(W[i] != V[i] for i in S) for S in sets)
            collisions += 1
    assert 2**5 < len(words) <= 2**6
    print("membership rank", rank, "reach cases", len(Gs)*len(Ts),
          "local legal comparisons", separate, "opposite-answer witnesses", collisions)


def gap():
    # Dot-product incidence. For each left subset take every common neighbor.
    for d in range(1, 5):
        nonzero = range(1, 2**d)
        rows = {i: {j for j in nonzero if (i & j).bit_count() % 2} for i in nonzero}
        h = 2**(d - 1)
        assert sum(map(len, rows.values())) == len(nonzero)*h
        assert all(((1 << i) in rows[1 << j]) == (i == j)
                   for i, j in product(range(d), repeat=2))
        best = 0
        for A in subsets(nonzero):
            if A:
                cols = set.intersection(*(rows[i] for i in A))
                best = max(best, len(cols)*len(A))
        assert best == h
    print("dot-product rectangle sizes checked through dimension 4")


def parameters():
    # Integer bounds around ceilings, the change from complements to
    # sampled supports, and the extreme allowed supplier budget.
    tested, repeated = 0, 0
    for b in (512, 513, 519, 520, 1023, 4096):
        k = b//8
        r = 2**k
        for R in (1089, 1090, 128*k - 1, 128*k, 128*k + 1, 2**32 + 1,
                  10**20, 2**(2*b)):
            top = isqrt(b*b*R)
            for p in {0, 1, b-1, b, b+1, top//2, top-1, top}:
                t = 32*p//b + 1
                D = R//t
                s = D//512
                n = (D + 128*k - 1)//(128*k)
                N = n*r
                assert 1 <= D and t*D <= R <= 2*t*D
                assert N >= 2*D and N**32 >= (2**b)*D**32 and t*b > 32*p
                assert (2**(b-k)*(s+1))**2 >= 2**b * (3*N)**2
                if n > 1:
                    assert 64*k*n <= D and 4*s <= k*n
                    assert (D+1)//2 >= 32*k*n and k**3 >= 768*5*k
                    repeated += 1
                else:
                    assert s+1 <= D <= r
                assert 65536*b*D*(p+b) >= 1024*b*b*R
                tested += 1
    print("parameter tuples", tested, "using repeated tags", repeated)


if __name__ == "__main__":
    progress()
    sampling()
    tagged()
    gap()
    parameters()
