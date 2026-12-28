"""Finite layers, projected width, and the two sample scales. No CLOCK simulation."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def masks(n, k):
    return [sum(1 << j for j in c) for c in combinations(range(n), k)]


def projected():
    # Two groups, two lengths per group, four words per population.
    # Both lengths currently read exactly the same population.
    half = masks(4, 2)
    clauses = masks(16, 1)+masks(16, 2)
    terms = [((x | (x >> 4)) & 15, ((x >> 8) | (x >> 12)) & 15) for x in clauses]
    cases = 0
    limits = 0
    # Freeze outside sets. Exercise every superset and both spike positions.
    for size in (3, 4):
        scale = [F(0), F(size, 2), F(comb(size, 2))]
        big = masks(4, size)
        for first, last in combinations(range(len(clauses)), 2):
            k = max(clauses[i].bit_count() for i in (first, last))
            changes = 0
            for group, outside, H in product((0, 1), half, big):
                local = []
                for i in (first, last):
                    p = terms[i]
                    if p[1-group] & ~outside == 0:
                        local.append((p[group], (clauses[i] >> (8*group)) & 255))
                top = any(a & ~H == 0 for a, _ in local)
                bottom = any(a == 0 for a, _ in local)
                changes += top-bottom
                if top and not bottom:
                    d = min(a.bit_count() for a, _ in local if a & ~H == 0)
                    retained = sum(any(a & ~A == 0 for a, _ in local)
                                   for A in half if A & ~H == 0)
                    assert scale[d]*retained >= comb(size, 2)
                for A in half:
                    if A & ~H:
                        continue
                    for side in (0, 1):
                        lo = A << (4*side)
                        hi = lo | (H << (4*(1-side)))
                        low = any(t & ~lo == 0 for _, t in local)
                        high = any(t & ~hi == 0 for _, t in local)
                        assert bottom <= low <= high <= top
                        cases += 1
            assert F(changes, len(half)*len(big)) <= max(k*scale[1], scale[k])
            limits += 1
    return cases, limits


def endpoints():
    tests = 0
    for m in range(2, 84, 2):
        for h in range((2*m+2)//3, m+1):
            f = [F(0)]+[F(comb(h, d), comb(m//2, d)) for d in range(1, m//2+1)]
            best = [F(0)]
            for k in range(1, m//2+1):
                best.append(max(f[d]+best[k-d] for d in range(1, k+1)))
                assert best[k] == max(k*f[1], f[k])
                tests += 1
    return tests


def independent_trials():
    # Exhaust the joint law of the windows used to seed the trials.
    tested = 0
    for length, count in ((2, 3), (3, 4), (4, 5)):
        law = {}
        for i, j in combinations(range(count), 2):
            law[i, j] = [0]*(1 << (2*length))
        mask = (1 << length)-1
        for X in range(1 << length):
            for Y in range(1 << (length+count-1)):
                seeds = [X ^ ((Y >> i) & mask) for i in range(count)]
                for (i, j), freq in law.items():
                    freq[(seeds[i] << length) | seeds[j]] += 1
        for freq in law.values():
            assert min(freq) == max(freq) and min(freq) > 0
            tested += 1
    return tested


def growing():
    valid = 0
    first = {}
    for h in (F(2, 3), F(3, 4), F(1)):
        for J in range(1, 201):
            n = 2**J
            k = 1
            while (2*h)**k < 64*(J+1):
                k += 1
            assert (2*h)**(k-1) < 64*(J+1)
            need = 8/h**k
            trials = -(-need.numerator//need.denominator)
            B = 1 << (4*k-1).bit_length()
            ideal = (J+1)*F(trials, 2**k)
            assert ideal <= F(9, 64)
            if 2*n < B**2 or trials > n:
                continue
            err = F((k-1)*(B-1)*B**2, 2*n)
            if trials*(J+1)*err > F(1, 8):
                continue
            assert 4*n+4*n+trials-1 <= 9*n
            assert trials*(h**k-err) >= 7
            assert (J+1)*trials*(F(1, 2**k)+err) < F(1, 3)
            first.setdefault(str(h), J)
            valid += 1
    return valid, first


if __name__ == "__main__":
    print("one-length projections and family bounds", *projected())
    print("integer partition optima", endpoints())
    print("independent window pairs", independent_trials())
    print("finite seed budgets, first passing J in scan", *growing())
