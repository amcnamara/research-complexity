"""Exact tests of the scalar and coefficient inequalities. No machine search."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def abstract_votes():
    # Name 1 always wins and name 2 always loses. On k of N further names
    # take exactly k/2 successes uniformly. Restrict to smaller query sets.
    checked = 0
    for k in range(2, 22, 2):
        for N in range(k + 2, 3*k + 1, 2):
            def atom(t, wins):
                left = k//2 - wins
                return F(comb(k-t, left), comb(k, k//2)) if 0 <= left <= k-t else F(0)
            for t in range(k + 1):
                assert sum(comb(t, w)*atom(t, w) for w in range(t+1)) == 1
                for w in range(t+1):
                    if t < k:
                        assert atom(t, w) == atom(t+1, w) + atom(t+1, w+1)
                    if atom(t, w):
                        assert 0 <= N//2-w <= N-t
            # The random part Y has second moment E[Y]+E[Y(Y-1)].
            n = N+2
            y = N*atom(1, 1)
            b = 1+y
            b2 = 1 + 2*y + y + N*(N-1)*atom(2, 2)
            Q = 4*b2-4*n*b+n*n
            assert 2*b == n and Q == F(N*(k-N), k-1) < 0
            checked += 1
    print("abstract negative scalar controls", checked)


def factors(xs, size):
    # Coefficients from a sequential recurrence.
    a = [F(1)] + [F(0)]*(size-1)
    for x in xs:
        v = F(0)
        out = []
        for u in a:
            w = x*u-(1-x*x)*v
            nxt = u+x*v
            assert w*w+(1-x*x)*nxt*nxt == u*u+(1-x*x)*v*v
            out.append(w)
            v = nxt
        assert sum(w*w for w in out) + (1-x*x)*v*v == sum(u*u for u in a)
        a = out
    assert sum(u*u for u in a) <= 1
    return a


def test_residues():
    checked = mixtures = 0
    for N, m in ((5, 2), (8, 5), (13, 7), (19, 17), (37, 20)):
        delta = F(m, 8*N)
        for D in range(1, 9):
            xs = [1-2*delta+i*delta/D for i in range(D)]
            a = prod(xs)
            t = factors(xs, m)
            # Independently evaluate the partial fractions at their poles.
            weights = [(x-1/x)*prod((y-1/x)/(1-y/x) for y in xs if y != x)
                       for x in xs]
            limit = 2*D*(D/delta)**(D-1)
            assert sum(map(abs, weights)) <= limit
            for i, val in enumerate(t):
                assert val == int(i == 0)/a + sum(w*x**i for w, x in zip(weights, xs))
                checked += 1
            for den in (1, 1 << 771):
                c = [F((i*i+11)*(-1)**i, den*(i+1)) for i in range(m)]
                S = [sum(u*comb(N-1-i, ell) for i, u in enumerate(c))
                     for ell in range(N)]
                for x in xs:
                    p = sum(u*x**i for i, u in enumerate(c))
                    terms = [(1-x)**ell*x**(N-1-ell) for ell in range(N)]
                    assert sum(terms) <= 1
                    assert p == sum(v*w for v, w in zip(S, terms))
                    tail = abs(sum(v*w for v, w in zip(S[m+1:], terms[m+1:])))
                    assert tail <= sum(map(abs, c)) * (2-x)**(N-1) / (1 << m)
                    mixtures += 1
    print("partial fraction coefficients, binomial mixtures", checked, mixtures)


def large_example():
    # A numerical instance of the separation inequalities, not a graph.
    m, N, s = 1 << 16, (1 << 16)+1, 1 << 17
    delta = F(m, 8*N)
    D = -(-((4*s*s).bit_length()-1) // delta)
    limit = 2*D*(D/delta)**(D-1)
    # exp(-y) <= 2^-floor(y) for y >= 0.
    assert 4*s*s <= 1 << int(delta*D)
    assert 3*limit <= 1 << int(delta*m)
    print("m, N, side, factors, upper bits of weight sum",
          m, N, s, D, (limit.numerator//limit.denominator).bit_length())


def projected_lists():
    # Two roles may retain the same name. The omitted site can already be
    # observed. Preserve a fixed extra observation through every replacement.
    entries = mentions = old = 0
    for size in range(4, 9):
        for N in range(2, size+1):
            words = {w: F(1, 1 << (1+(i*127) % 701))
                     for i, w in enumerate(combinations(range(size), N))}
            for anchor, r in product(range(size), range(1, N)):
                def mass(names):
                    return sum(b for w, b in words.items()
                               if anchor in w and names.issubset(w))
                for names in combinations(range(size), r):
                    chosen = set(names)
                    for z in set(range(names[-1])) - chosen:
                        b = mass(chosen | {z})
                        if not b:
                            continue
                        new = (chosen-{names[-1]}) | {z}
                        assert len(new) == r and max(new) < max(chosen)
                        assert b <= mass(new)
                        entries += 1
                        mentions += z == anchor
                        old += names[-1] == anchor
    assert mentions and old
    print("replacements, incoming already retained, outgoing still retained",
          entries, mentions, old)


if __name__ == "__main__":
    abstract_votes()
    test_residues()
    large_example()
    projected_lists()
