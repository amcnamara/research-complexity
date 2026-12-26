"""Half subsets, opposite threshold orders and calibrated forced-yes clips."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import comb


def votes():
    cases = hidden_equal = 0
    for m in range(1, 6):
        L = 2*m
        sets = list(combinations(range(L), m))
        flat = sum(max(m-2*len(set(S) & set(range(m))), 0) for S in sets)
        assert 48*flat*flat >= m*len(sets)**2
        for items in combinations_with_replacement(range(L), m+1):
            if len(set(items)) > m:
                continue
            w = [items.count(i) for i in range(L)]
            total = sum(w)
            # Numerator at denominator L*total for each index.
            gap = [total*i-L*sum(w[:i]) for i in range(L+1)]
            forward = sum(max(x, 0) for x in gap)
            reverse = sum(max(total*i-L*sum(w[L-i:]), 0) for i in range(L+1))
            assert forward + reverse == sum(map(abs, gap))
            assert 2*(forward + reverse) >= m*total
            hidden_equal += 2*(forward + reverse) == m*total
            exposure = sum(max(total-2*sum(w[i] for i in S), 0) for S in sets)
            assert exposure*m >= flat*total
            cases += 1
    print("weighted marker populations, hidden equality", cases, hidden_equal)


def forced():
    # W is central. Synthetic threshold with off-end sentinel ranks.
    cases = 0
    for N in (10, 18, 24):
        for D in range(1, N//3+1):
            for W in range((N+2)//3, (2*N)//3+1):
                for L in range(N+2):
                    outcomes = []
                    for lo in (L-D, L):
                        def clip(bit):
                            return int(W >= lo+D or (W >= lo and bit))
                        for bit in (0, 1):
                            assert (clip(bit) or clip(1)) == clip(1)
                        outcomes.append(clip(1)-clip(0))
                    assert sum(outcomes) == int(W-D < L <= W+D)
                    cases += 1
    print("two placements and forced label", cases)


def mixtures():
    count = 0
    for m in range(1, 15):
        t = sum(max(m-2*i, 0)*comb(m, i)**2 for i in range(m+1))
        full = F(t, 2*m*comb(2*m, m))
        hidden = F(1, 16*(2*m+1))
        for h in (F(1, 2), F(1, 7), F(1, 19), F(1, 80)):
            for z in (F(i, 100) for i in range(101)):
                for g in (full, hidden):
                    assert ((1-z)*h + z*g)/2 >= min(h, g)/2
                    count += 1
    print("mixture checks", count)


if __name__ == "__main__":
    votes()
    forced()
    mixtures()
