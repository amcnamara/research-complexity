"""Check routing independently of vector data, then the fixed slice controls."""
from collections import Counter
from itertools import combinations
from math import comb, isqrt
from functools import reduce
from operator import xor


def schedules():
    # Each live slot carries its possible source histories, recording every
    # predecessor choice. These names are test probes only, never part of cost.
    counts = Counter()
    alias = None
    for n in range(1, 10):
        a0 = n // 2
        for g in range(1, min(n - a0 + 1, 5) + 1):
            for bits in range(1 << n):
                if not a0 <= bits.bit_count() < a0+g:
                    continue
                for a in range(a0, a0+g):
                    counts["input and anchor"] += 1
                    by_count = [set() for _ in range(a+1)]
                    by_residue = [set() for _ in range(g)]
                    for i in range(n+1):
                        x = (bits & ((1 << i) - 1)).bit_count()
                        y = (bits >> i).bit_count()
                        live = [w <= x and a-w <= y for w in range(a+1)]
                        if i == 0:
                            previous = live
                            if live[0]:
                                by_count[0] = {0}
                                by_residue[0] = {0}
                            continue
                        value = 1 << (i-1)
                        expected = [set() for _ in range(a+1)]
                        for w in range(a+1):
                            if live[w]:
                                expected[w] |= by_count[w]
                                if w and value & bits:
                                    expected[w] |= {u | value for u in by_count[w-1]}
                        new = [set() for _ in range(g)]
                        for s in range(g):
                            indices = range(s, a+1, g)
                            skip = any(live[w] and previous[w] for w in indices)
                            take = (bits & value) and any(w and live[w] and previous[w-1] for w in indices)
                            if skip:
                                new[s] |= by_residue[s]
                            if take:
                                new[s] |= {u | value for u in by_residue[(s-1) % g]}
                                counts["wrap" if not s else "straight"] += 1
                            hot = [w for w in indices if live[w]]
                            assert len(hot) <= 1
                            assert new[s] == (expected[hot[0]] if hot else set())
                            if hot and not skip and by_residue[s]:
                                counts["wrong skips blocked"] += 1
                                if alias is None and g >= 2:
                                    alias = n, g, bits, a, i, s, hot[0], sorted(by_residue[s])
                            if hot and hot[0] and value & bits:
                                assert previous[hot[0]-1] and take

                            if take:
                                # Probe a basis of all public row coefficient patterns.
                                for row in range(1, a+1):
                                    one = any(live[w] and row == w for w in indices if w > 0)
                                    zero = any(live[w] and row != w for w in indices if w > 0)
                                    assert (one, zero) == (row == hot[0], row != hot[0])
                        previous, by_count, by_residue = live, expected, new
                    assert by_residue[a % g] == by_count[a]
                    assert len(by_count[a]) == comb(bits.bit_count(), a)
    assert alias and counts["wrong skips blocked"]
    # If w>0 is live and i enabled then the previous prefix has at least
    # w-1 ones and the previous suffix has at least a-w+1.
    # The assertion in the loop checks this for each applicable step.
    print("prefix counts", dict(counts))
    print("first erroneous unguarded skip", alias)


def stress():
    # The top unit summand has already been quotiented away.
    # Every subset of common entries changes both weights equally.
    masks = contractions = 0
    for g in range(2, 12):
        cols = (3, 5, 6, 4) + tuple(1 << i for i in range(3, g+1))
        far = set(range(len(cols))) - {3}
        assert len(far) == g+1
        sums = {reduce(xor, s, 0) for j in range(g+2)
                for s in combinations([cols[k] for k in far], j)}
        assert 1 not in sums and len(sums) == 2**g
        assert [(i, j) for i, j in combinations(range(len(cols)), 2) if cols[i]^cols[j] == 1] == [(1, 3)]
        for b in range(g-1):
            for t in combinations(range(4, len(cols)), b):
                active = {1, 3, *t}
                assert cols[1]^cols[3] == 1 and len(active) == b+2
                masks += 1
                for retained in range(2*g+1):
                    assert all(len(far - {j}) + retained >= len(active) + retained
                               for j in set(range(len(cols))) - active)
                    contractions += 1
    print("low masks", masks, "retained-count tests", contractions)


def budgets():
    tests = 0
    # The finite inequalities are evaluated in the exponent, with u >= ell.
    # Powers here stand for worst-case component counts, not hardware timing.
    for u in range(16, 251):
        r = 1 + isqrt(20*u - 1)
        p = 16*u + 1
        # Multiply all error terms by 2^(6p) before adding.
        assert (1 << (2*u)) * ((4 << (6*p-20*u)) + 1 + (p << (4*p))) <= 1 << (6*p-u)
        for g in range(16, u+1):
            b = 7*g + r
            d = b + 6
            q = g+b+d+6
            assert d+2*q == 37*g+5*r+30
            assert g+b+d-1 == q-7
            # Fourth power of 2*sqrt(9*2^-g) <= 2^-g/4 raised to fourth.
            assert 16*81 <= 1 << g
            tests += 1
    print("integer parameter checks", tests)


if __name__ == "__main__":
    schedules()
    stress()
    budgets()
