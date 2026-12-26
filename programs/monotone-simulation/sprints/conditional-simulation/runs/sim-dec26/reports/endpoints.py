"""Finite checks for the endpoint control and relabelling bound."""
from itertools import combinations, product
from math import comb


def fixed():
    pairs = ties = comparisons = 0
    for u in range(6, 21):
        k = (u+1)//2
        yes = set(combinations(range(k), 2))
        e = (k, k+1)
        for lost in yes:
            no = (yes-{lost}) | {e}
            assert len(yes) == len(no) and e not in yes and e in no
            # Only the first k vertices could still host a k-clique.
            assert lost not in no and k > 2
            pairs += 1
    for j in range(1, 41):
        for b in range(j):
            for fy, fn in product(range(2), repeat=2):
                for t in range(1, j+2):
                    assert (b+fy >= t) <= (b+1+fn >= t)
                    comparisons += 1
            assert sum(b+1 >= t for t in range(1, j+2)) == b+1
            ties += 1
    return pairs, comparisons, ties


def random_order():
    # Unit counts over all common uniform thresholds, no floating point.
    cases = exact = 0
    for m in (3, 6, 10):
        for j in range(1, 4):
            for lo in range(m+1):
                for hi in range(lo, m+1):
                    # All symmetric increasing cuts on the j sampled bits.
                    left = [0]*(j+1)
                    right = [0]*(j+1)
                    for z in product(range(m), repeat=j):
                        left[sum(x < lo for x in z)] += 1
                        right[sum(x < hi for x in z)] += 1
                    for t in range(1, j+1):
                        gap = sum(right[t:])-sum(left[t:])
                        assert 0 <= gap*m <= j*(hi-lo)*m**j
                        exact += gap*m == j*(hi-lo)*m**j > 0
                        cases += 1
    return cases, exact


if __name__ == "__main__":
    print("pairs, comparisons, ties", fixed())
    print("tails, positive equalities", random_order())
