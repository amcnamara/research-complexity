"""Finite inverse-inclusion and local support checks. Standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def test_edits():
    n = 4
    words = range(1 << n)
    queries = [(1 << i) | (1 << ((i+1) % n)) for i in range(n)]
    profiles = 0
    biased = 0
    conditionals = 0
    # Fair binary inputs, reveal masks, a single feedback bit giving mask parity.
    for f in range(2):
        old = Counter()
        for real in words:
            flag = real ^ ((real.bit_count() % 2) ^ f)
            old[flag] += 1
            for x, coin in product(words, range(2)):
                def output(mask):
                    return [coin ^ ((x & mask & q).bit_count() % 2) for q in queries]
                previous = output(flag)
                legal = output(real)
                corrected = legal[:]
                corrected[3] = 0  # deterministic support repair, as a test
                for subset in words:
                    site = [i for i in range(n) if (x & subset) >> i & 1]
                    delta = sum(corrected[i] - previous[i] for i in site)
                    estimates = []
                    naive = []
                    for sample in words:
                        support = sum(2*(corrected[i]-legal[i]) for i in site
                                      if (sample >> i) & 1)
                        missing = [i for i in site if (queries[i] & (flag ^ real))
                                   and (sample & queries[i]) == queries[i]]
                        # Every query here already includes its own index.
                        moved = sum(legal[i] - previous[i] for i in missing)
                        estimates.append(support + 4*moved)
                        naive.append(support + 2*moved)
                    assert sum(estimates) == len(words)*delta
                    biased += sum(naive) != len(words)*delta
                    variance = F(sum((z-delta)**2 for z in estimates), len(words))
                    # Ordered-pair sample covariance. The two parts share the same audit.
                    terms = [(1 << i, corrected[i]-legal[i]) for i in site]
                    terms += [(queries[i], legal[i]-previous[i]) for i in site]
                    exact = sum(a*b*(2**((u & v).bit_count())-1)
                                for u, a in terms for v, b in terms)
                    assert variance == exact
                    profiles += 1
        assert old == Counter({a: 2 for a in words if a.bit_count() % 2 == f})
        conditionals += len(old)
    assert biased > 0
    return profiles, biased, conditionals


def test_support():
    # Observation 0 is certain at state 0, state 1 has both observation atoms.
    # Report 1 is forbidden at state 0, report 0 is forbidden at state 1.
    cutoff = F(1, 4)
    unflagged = pruned = 0
    for x, p, q in product(range(2), range(9), range(9)):
        observation = [1, 0] if x == 0 else [F(1, 3), F(2, 3)]
        kernels = [[1-F(z, 8), F(z, 8)] for z in (p, q)]
        bad = sum(prob * row[1-x] for prob, row in zip(observation, kernels))
        if bad > cutoff / 3:
            continue
        unflagged += 1
        for prob, row in zip(observation, kernels):
            if prob == 0:
                continue
            for y in range(2):
                if row[y] == 0:
                    continue
                if row[y] <= cutoff:
                    y = int(row[1] > row[0])
                    pruned += 1
                assert y == x
    return unflagged, pruned


if __name__ == "__main__":
    print("Edit estimates, biased naive controls, conditional masks:", test_edits())
    print("Unflagged kernels, positive-mass pruned proposals:", test_support())
