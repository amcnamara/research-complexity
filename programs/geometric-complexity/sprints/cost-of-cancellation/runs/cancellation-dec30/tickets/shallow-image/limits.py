"""Exact finite controls for the coupling and parallel observation arguments."""
from fractions import Fraction
from itertools import product
from math import comb

from checks import rank


def coupling():
    # Disjoint matching switches, marks equated within each group.
    # Read one weighted sum from the cube of common group marks.
    # Every endpoint lift of the interval uses every block.
    tests = 0
    for parts in ((1,), (2,), (4,), (6,), (2, 3), (3, 3, 2)):
        m = sum(parts)
        groups = []
        rows = []
        pos = 0
        for size in parts:
            group = list(range(pos, pos+size))
            groups.append(group)
            for i in group[1:]:
                rows.append([int(j == i) - int(j == i-1) for j in range(m)])
            pos += size
        h = rank(rows)
        assert h == m - len(groups)
        # Detecting coordinate of an edge with nontrivial kernel.
        # Tight rows give the rank, inactive box walls are omitted.
        for weights in product((1, 2), repeat=m):
            aug = rows + [list(weights)]
            chosen = []
            for j in range(m):
                trial = chosen + [j]
                if rank([[a[i] for i in trial] for a in aug]) == len(trial):
                    chosen = trial
            assert len(chosen) == h + 1
            # The chosen columns include a complete group, which can
            # supply a displacement realizing the whole output change.
            group = next(g for g in groups if set(g) <= set(chosen))
            mult = Fraction(sum(weights), sum(weights[j] for j in group))
            d = [mult if j in group else 0 for j in range(m)]
            assert all(sum(x*y for x, y in zip(a,d)) == 0 for a in rows)
            assert sum(x*y for x, y in zip(weights,d)) == sum(weights)
            for sign in (-1,1):
                y = [Fraction(1,2) + sign*step/(3*mult) for step in d]
                assert all(0 < x < 1 for x in y)
            tests += 1
    print("active-row compressions", tests)


def mixed():
    # Two independent prices on the two matchings of one four-cycle.
    # Step i kills the price reading against (1, i+2) but advances
    # the difference of the two scores by one.
    count = 0
    for q in range(2, 9):
        steps = [(Fraction(i+2, i+3), Fraction(-1, i+3)) for i in range(q)]
        for scale in (1, 5, 101):
            expected = observed = 0
            for mask in product((0,1), repeat=q):
                x = scale*(Fraction(1,2)-q + sum(m*z[0] for m,z in zip(mask,steps)))
                y = scale*sum(m*z[1] for m,z in zip(mask,steps))
                sgn = (-1)**(q-sum(mask))
                expected += sgn*max(x, y)
                # Deliberately discontinuous individual readings.
                observed += sgn*(7*x-y + sum(int(x+(i+2)*y > -2) for i in range(q)))
                count += 1
            assert observed == 0 and expected == Fraction(scale,2)
    print("mixed difference evaluations", count)


def budgets():
    # Use exp(-z) <= 2^(-floor(z)) and (3/2)^2 > 2.
    # This checks a nonvacuous near-full-dimensional regime.
    for a in (64, 96, 128):
        n = 2**a
        N = n+1
        D = comb(N, 2)
        ell = 2**(a//4)
        t = 2**(a//2)
        k = 16*t*(4 + a + 3*a*ell)
        # Compare binary exponents for M=n^3. At the first order
        # the sufficient codimension exceeds the ambient dimension.
        assert 2 + a + 3*a*ell < k//(16*t)
        if a == 64:
            assert 128*N*k > D
        else:
            assert 128*N*k < D//2
        d = 2**(a//4)
        B = n**4
        assert t-1 > d*(2*(t-1)*B).bit_length() + 2*5*a
    print("orders checked", 3)


if __name__ == "__main__":
    coupling()
    mixed()
    budgets()
