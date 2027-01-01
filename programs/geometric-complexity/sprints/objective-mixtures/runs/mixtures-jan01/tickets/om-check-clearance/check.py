"""Exact finite controls for the conditional clearance argument.

The first example isolates translation and support. It has no small-diameter
hypothesis. The remaining checks test the numerical consequences of the
specified diameter without using any implementation of the outer polytope.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def segment_control():
    # r=3, k=9. H = {u: triangle sums <= 0, u_e >= -tau} + [0,v].
    # v=e_01-e_02. A free line in the lift has zero coefficient throughout.
    # Q uses the same segment and u in conv(0,-tau*e_34/2,-tau*ones/2).
    k = 9
    edges = list(combinations(range(k), 2))
    atoms = list(combinations(range(k), 3))
    triples = [tuple(edges.index(e) for e in combinations(A, 2)) for A in atoms]
    x, y, f = [edges.index(e) for e in ((0, 1), (0, 2), (3, 4))]
    inv_tau = 10**50
    gamma = 4*inv_tau
    # All 84 pure laws, a full tie, strict open winners one count apart,
    # and an exposed boundary segment. Integer weights omit a common divisor.
    laws = [((i, 1),) for i in range(len(atoms))]
    laws.append(tuple(enumerate([1]*len(atoms))))
    for extra in ((0, 1, 5), (0, 2, 5)):
        laws.append(tuple((i, 10**60+(A == extra)) for i, A in enumerate(atoms)))
    laws.append(tuple((i, 1+(A == (0, 2, 5))) for i, A in enumerate(atoms)
                      if f not in triples[i]))
    prices = []
    for law in laws:
        w = [0]*len(edges)
        for i, mass in law:
            for e in triples[i]:
                w[e] += mass
        prices.append((law, w, w[x]-w[y]))
    assert prices[-1][1][f] == 0 and prices[-1][2] < 0
    # The omitted endpoint -tau*e_34 is tight there. Its pair word points out.
    for scale in (1, gamma, gamma**2):
        assert -scale-inv_tau < -scale
    # The new endpoint at -tau/2 needs gamma >= 4/tau at the largest
    # coefficient of that coordinate. Test a smaller scale explicitly.
    assert -(gamma-1)-4*inv_tau < -2*(gamma-1)

    # Clear the common factor of six in all word vectors.
    words = entries = winners = losses = max_f = 0
    for s, t, *bits in product((0, 1), repeat=k+2):
        a = [2*t*(1-s)+3*(s-t)*(bits[i]+bits[j])+6*bits[i]*bits[j] for i, j in edges]
        max_f = max(max_f, a[f])
        words += 1
        word = []
        for A, T in zip(atoms, triples):
            hits = sum(bits[i] for i in A)
            value = 6*(t*(1-s)+(s-t)*hits+comb(hits, 2))
            assert sum(a[e] for e in T) == value >= 0
            word.append(value)
        for u in ([0]*len(edges), [-2*int(i == f) for i in range(len(edges))],
                  [-2]*len(edges)):
            # u is gamma times the unscaled base point of Q.
            moved = [6*c-g for c, g in zip(u, a)]
            assert min(moved) >= -24
            slack = [-sum(moved[e] for e in T) for T in triples]
            assert min(slack) >= 0
            for theta in (0, 1):
                # These two slacks and the triple slacks are fixed by the column.
                upper, lower = 6*gamma*(1-theta), 6*gamma*theta
                for law, w, slope in prices:
                    factored = (sum(mass*slack[i] for i, mass in law)
                                + max(slope, 0)*upper + max(-slope, 0)*lower)
                    gap = gamma*(max(0, slope)-slope*theta)-sum(c*p for c, p in zip(u, w))
                    assert gap >= 0
                    direct = sum(mass*word[i] for i, mass in law)+6*gap
                    assert factored == direct
                    entries += 1
                    winners += gap == 0
                    losses += gap > 0
    assert max_f == 12 and winners and losses
    print("words, laws, joint entries, winning columns, strict losers",
          words, len(laws), entries, winners, losses)

    # Pair coordinates and singleton tests do not suffice at a new contact.
    # Three disjoint unit edges have total mass three and singleton values
    # one half on the six endpoints, but one endpoint per edge gives a loss.
    matching = {(0, 1), (2, 3), (4, 5)}

    def deficit(V):
        return 1+sum(i in V and j in V for i, j in matching)-F(len(set(V) & set(range(6))), 2)

    assert all(deficit(V) >= 0 for i in range(3) for V in combinations(range(k), i))
    assert deficit({0, 2, 4}) == F(-1, 2)


def lg(size):
    assert size > 0
    return (size-1).bit_length()


def thresholds(p):
    k = len(p)
    r, h = k//3, lg(k)
    assert 3*r == k and min(p) >= 0 and max(p) <= 1 and sum(p) == r
    d = comb(k, 2)
    C = 32*d*(4*k+2)**2+2
    assert F(32, C) < F(1, 64*k*k)
    assert F(2*(d+4*k), C) < 2

    # In units of the grid step, the closed forbidden interval has radius 1/4.
    levels = range(3, h+1)
    bad = set()
    for x in set(p):
        hits = []
        for j in levels:
            center = 4*k*(x*2**j-1)
            left = center//1
            for a in (left, left+1):
                if 0 <= a <= k and 4*abs(center-a) <= 1:
                    hits.append((a, j))
        assert len(hits) <= 1
        bad.update(a for a, _ in hits)
    a = next(v for v in range(k+1) if v not in bad)
    alpha = 1+F(a, 4*k)
    groups = {j: [] for j in range(3, h+2)}
    for x in p:
        bits = []
        for j in levels:
            beta, delta = alpha/2**j, F(1, 32*k*2**j)
            assert abs(x-beta) > 2*delta
            assert abs(x-beta)-delta > F(32, C)
            bits.append(x > beta)
        assert bits == sorted(bits)
        groups[3+bits.index(True) if any(bits) else h+1].append(x)

    sizes, active, widths = {}, {}, []
    for j, values in groups.items():
        N, m = len(values), 4*2**j
        mass = sum(values)
        sizes[j] = N
        active[j] = j == 3 or (j <= h and N >= 8*m)
        if j > 3 and 8*m <= k:
            assert comb(k, m)**12 <= 2**(7*k) <= 2**(24*r)
        if active[j]:
            count = sum(comb(N, i) for i in range(min(N+1, m)))
            if N >= m:
                mu = sum(sorted(values)[:m])
                assert mu >= 4 and (mu**2-3*mu)/2 >= 2
        else:
            count = 2**N
        width = lg(count)
        if j == 3:
            assert width <= 32*lg(k+1)
        elif active[j]:
            assert (count+comb(N, m))**12 <= 2**(7*N)
            assert mass <= F(5*N, 32) and width <= N-mass+1
        elif j <= h:
            assert mass < 80 and width == N
        else:
            assert mass <= F(5, 4) and width == N
        widths.append((width, count))

    # Intervals abut even when several groups have size zero. Test first,
    # final, padded (if present) and all-ones codes, with trailing bits set.
    budget = 2*r+120*lg(2*k)
    used = sum(width for width, _ in widths)
    assert used <= budget
    for which in range(4):
        stream, want = 0, []
        for width, count in widths:
            code = [0, count-1, min(count, 2**width-1), 2**width-1][which]
            stream = (stream << width) | code
            want.append(code if code < count else 0)
        stream = (stream << (budget-used)) | (2**(budget-used)-1)
        start = 0
        for (width, count), expected in zip(widths, want):
            code = (stream >> (budget-start-width)) % 2**width
            assert (code if code < count else 0) == expected
            start += width
    return bad, sizes, active, used


def group_controls():
    # Marginal slice. Each of the first 2r coordinates blocks a different
    # shift exactly at a closed exclusion endpoint. Fill to mass r.
    for r in (3, 4, 7, 11, 21, 43):
        k = 3*r
        low = [(1+F(a, 4*k)+F((-1)**a, 16*k))/2**(3 if a % 2 else lg(k))
               for a in range(2*r)]
        bad, _, _, _ = thresholds(low+[(r-sum(low))/r]*r)
        assert set(range(2*r)) <= bad
    print("closed exclusion endpoints", 2*sum((3, 4, 7, 11, 21, 43)))

    r = 1024
    k = 3*r
    for eps in (F(0), F(1, 10**60)):
        _, sizes, _, used = thresholds([1-2*eps/3]*r+[eps/3]*(2*r))
        assert sizes[lg(k)+1] == 2*r and used > 2*r
        print("pure" if eps == 0 else "near pure", "tail, total bits", 2*r, used)

    # One law per case by sampling fixed numbers within disjoint blocks.
    # Toggle both intermediate groups across their activation thresholds.
    for n4, n5 in product((511, 512), (1023, 1024)):
        p = ([F(924, r)]*r+[F(50, n4)]*n4+[F(50, n5)]*n5
             + [F(0)]*(2*r-n4-n5))
        _, sizes, active, used = thresholds(p)
        assert (sizes[4], sizes[5]) == (n4, n5)
        assert (active[4], active[5]) == (n4 == 512, n5 == 1024)
        print("sizes, total bits", n4, n5, used)


if __name__ == "__main__":
    segment_control()
    group_controls()
