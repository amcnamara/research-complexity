"""Direct checks of the source coefficient tests. All arithmetic is exact."""
from fractions import Fraction
from itertools import combinations
from math import comb


def sets(U, k):
    return (frozenset(A) for A in combinations(sorted(U), k))


def mean_at_minus_one(f, S):
    s = len(S)
    return sum(Fraction((-1)**len(A)*v, comb(s, len(A)))
               for A, v in f.items() if A <= S)


def square(f):
    out = {}
    for A, x in f.items():
        for B, y in f.items():
            out[A | B] = out.get(A | B, 0)+x*y
    return out


def test_form(f, d, N, boolean):
    U = frozenset(range(N))
    coeff = {A: mean_at_minus_one(f, A) for A in sets(U, d)}
    sq = square(f)
    tested = 0
    for T in sets(U, 2*d):
        arms = list(sets(T, d))
        lhs = sum(Fraction((-1)**len(A & C), comb(2*d, len(A & C)))
                  * coeff[A]*coeff[C] for A in arms for C in arms)
        rhs = sum(coeff[A] for A in arms) / comb(2*d, d)
        assert lhs == mean_at_minus_one(sq, T)
        assert rhs == mean_at_minus_one(f, T)
        if boolean:
            assert lhs == rhs
        tested += 1
    for p in (5, 7, 11):
        if not 2*d+1 < p <= N+1:
            continue
        for S in sets(U, p-1):
            val = mean_at_minus_one(f, S)
            residue = val.numerator*pow(val.denominator, -1, p) % p
            assert residue == sum(x for A, x in f.items() if A <= S) % p
            if boolean:
                assert residue in (0, 1)
    return tested


def check_rows():
    # For degree two let u,v,w denote entries sharing the same red index.
    # Three equal entries must be 0 or -1/2. Only one outlier is possible.
    for a in (0, Fraction(-1, 2)):
        b = 1+5*a
        def gap(u, v, w):
            return u*u+v*v+w*w-u-v-w-3*(u*v+u*w+v*w)
        assert gap(a, a, a) == gap(a, a, b) == 0
        assert gap(a, b, b) != 0
    signed = {frozenset([0]): -1}
    pair = frozenset((0, 1))
    # Correct pure data alone need not pass (2).
    assert mean_at_minus_one(signed, pair) == Fraction(1, 2)
    assert mean_at_minus_one(square(signed), pair) == Fraction(-1, 2)


if __name__ == "__main__":
    count = 0
    for d in range(1, 4):
        n = 2*d+3
        universe = frozenset(range(n))
        sparse = {A: (sum(1 << i for i in A) % 7)-3
                  for s in range(d+1) for A in sets(universe, s)}
        count += test_form(sparse, d, n, False)
        # OR on a fixed set is idempotent and genuinely label-dependent.
        clause = {A: (-1)**(len(A)+1)
                  for s in range(1, d+1) for A in sets(range(d), s)}
        count += test_form(clause, d, n, True)
    check_rows()
    print(count, "exact ordered-pair tests, prime residues and controls passed")
