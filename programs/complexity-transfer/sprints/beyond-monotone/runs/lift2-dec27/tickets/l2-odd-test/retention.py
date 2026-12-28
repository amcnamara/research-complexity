"""Finite counting controls for partial.md. Integer arithmetic throughout."""
from collections import Counter
from itertools import combinations
from math import comb

from examples import add, bits, gram, rank, vector


def lines():
    # Evaluation of constants and linear forms on three bits. Designate
    # zero as target and one nonzero point as the sole fixed column.
    full = [8+i for i in range(8)]
    assert rank(full) == 4 and not any(gram(full, 4))
    target, fixed, *variables = full
    law = []
    for support in combinations(range(6), 3):
        cols = [variables[i] for i in support]
        if add(cols) == target and rank(cols+[fixed]) == 4:
            law.append(vector(support))
    assert len(law) == 4 and all((x & y).bit_count() % 2 for x in law for y in law)
    for s in range(64):
        covered = [x for x in law if x & s == x]
        def test(w):
            return int(any(w & z == z for z in covered))
        assert len(covered) == sum(test(x)-test(63 ^ x) for x in law)
    return law


def retention():
    law = lines()
    q, cases, tails = 6, 0, 0
    for t in range(1, q+1):
        a = q//t
        # State = final set seen so far, number of truncated draws.
        paths = Counter({(0, 0): 1})
        for s in range(1, 13):
            extended = Counter()
            for (u, truncated), mult in paths.items():
                for z in law:
                    fresh = list(bits(z & ~u))
                    v = u | vector(fresh[:t])
                    n = truncated+int(len(fresh) > t)
                    assert n*t <= v.bit_count() <= s*t
                    extended[v, n] += mult
            paths = extended
            if s <= a:
                continue
            final = Counter()
            for (u, n), count in paths.items():
                assert n <= a
                final[u] += count
            assert sum(final.values()) == len(law)**s
            for u, count in final.items():
                h = sum(z & u == z for z in law)
                assert count <= comb(s, a)*len(law)**a*h**(s-a)
                cases += 1
            for denom in (2, 4, 8):
                bad = 0
                for u, count in final.items():
                    h = sum(z & u == z for z in law)
                    if denom*(1 << q)*comb(s, a)*h**(s-a) < len(law)**(s-a):
                        bad += count
                assert denom*bad <= len(law)**s
                tails += 1
    print("covered support sets, sample tail checks", cases, tails)


if __name__ == "__main__":
    retention()
