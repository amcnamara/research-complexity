"""Finite checks for retained unanimity, missed positions, and thinning."""

from fractions import Fraction as F
from itertools import product
from crossing import increasing, response


def masks(sets, sample):
    return tuple(sum(1 << i for i, x in enumerate(sample) if A >> x & 1) for A in sets)


def retained():
    monotone = hit = converse = 0
    # Three labels, all events on three equally likely atoms. The designated
    # label is 0. Symmetry gives the other two choices.
    for k in range(1, 4):
        pop = 3**k
        tests = list(increasing(k))
        full = (1 << k)-1
        for sets in product(range(8), repeat=3):
            size = sets[0].bit_count()
            diff = [(sets[0] & ~s).bit_count() for s in sets]
            inp = [masks(sets, z) for z in product(range(3), repeat=k)]
            for b in (1, 2):
                unanimous = sum(m[0] == full and m.count(full) <= b for m in inp)
                for eps in range(4):
                    close = sum(y <= eps for y in diff)
                    if close <= b:
                        covers = sum(all(d <= eps or (m[0] & ~m[j])
                                         for j, d in enumerate(diff)) for m in inp)
                        assert unanimous*pop >= covers*size**k
                        hit += 1
                for f in tests:
                    u = 0
                    for m in inp:
                        if f[m[0]] and sum(f[v] for v in m) <= b:
                            u += 1
                            # After replacing all observations outside A_0,
                            # any newly unanimous label passes the old test.
                            assert sum(m[0] & ~z == 0 for z in m) <= b
                    assert u*size**k <= unanimous*pop
                    if u:
                        assert u*3 <= k*size*pop
                    monotone += 1
                    for eps in range(4):
                        if sum(y <= eps for y in diff) > b:
                            assert 3*u <= b*k*eps*pop
                            converse += 1
    return monotone, hit, converse


def thinning():
    count = 0
    for n in range(1, 8):
        for S in range(1 << n):
            for r in range(n):
                bit = 1 << r
                diff = sum(bool(S & (M | bit))-bool(S & M)
                           for M in range(1 << n) if not (M & bit))
                assert diff == ((1 << (n-S.bit_count())) if S & bit else 0)
                count += 1
    return count


def endpoint():
    cases = 0
    for N in (4, 8, 16, 32, 64):
        a = 1 << N
        bound = int("10"*(N//2), 2)
        assert bound == 2*a//3
        # High event [a/4,a), background [0,bound), empty exceptional label.
        assert a-bound > a//3 and bound > a//4
        if N <= 16:
            high = {x for x in range(a) if x >> (N-2)}
            background = set(range(bound))
            assert len(high-background) == a-bound
        for k in range(1, 4):
            for f in increasing(k):
                assert 0 <= response(f, F(2, 3))-response(f, F(bound, a)) <= F(k, a)
                cases += 1
    return cases


if __name__ == "__main__":
    print("unanimity, directed hits, converse", *retained())
    print("thinning", thinning())
    print("repeated background", endpoint())
