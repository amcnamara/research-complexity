"""Finite verification of the weighted examples and the two-list decoder."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, floor


def bits(mask):
    while mask:
        yield mask & -mask
        mask &= mask - 1


def subsets(mask, size):
    return [sum(s) for s in combinations(bits(mask), size)]


def constant(mask, test):
    if not mask:
        return None
    part = mask & test
    if part == mask:
        return 1
    return 0 if not part else None


def decode(secondary, first, test):
    for collection in (first, secondary):
        for mask in collection:
            bit = constant(mask, test)
            if bit is not None:
                return bit
    return 0


def test_lists():
    # Arbitrary nonempty masks on three positions. Only the structural
    # conditions used by the final decoder are imposed.
    nonempty = range(1, 8)
    families = choices = forced = rescued = 0
    for f in range(1, 128):
        full = tuple(s for s in nonempty if f >> (s-1) & 1)
        if any(not (a & b) for a, b in combinations(full, 2)):
            continue
        families += 1
        for g in range(1, 128):
            primitive = tuple(s for s in nonempty if g >> (s-1) & 1)
            if any(not any(p & s == p for p in primitive) for s in full):
                continue
            override = tuple(s for s in full if any(not p & s for p in primitive))
            choices += 1
            for test in range(8):
                answer = decode(primitive, override, test)
                for s in full:
                    bit = constant(s, test)
                    if bit is not None:
                        forced += 1
                        assert bit == answer
                        if decode(primitive, (), test) != bit:
                            assert s in override
                            rescued += 1
    assert rescued > 0
    print(f"lists: {families} families, {choices} choices, {forced} answers, "
          f"{rescued} first-constant errors repaired")


def measure(mask, weights):
    return sum((weights[i] for i in bits(mask)), F())


def tiny():
    # Unequal pairs. The optimal fractional cover uses all balanced cuts.
    for n in (4, 6, 8, 10, 12, 16):
        universe = (1 << n)-1
        side = n//2
        cover = subsets(universe, side)
        single = F(1, comb(n-2, side-1))
        mass = len(cover)*single
        assert mass == F(n*(n-1), side*(n-side))
        by_q = [[u for u in cover if not u & z] for z in bits(universe)]
        for z, uses in zip(bits(universe), by_q):
            assert len(uses)*single == mass/2
            assert len(uses) == len(set(uses))
            for x in bits(universe):
                assert sum(bool(i & x) for i in uses)*single == int(x != z)
        # Question excluding the first supplier is undecided on the exact
        # votes. All other labels occur only on the other suppliers.
        weights = {x: F(1, 2*(n-1)) for x in bits(universe)}
        weights[1] = F(1, 2)
        assert measure(universe, weights) == 1
        assert all(measure(z, weights) <= F(1, 2) for z in bits(universe))
        assert mass/2 < 2
        assert measure(universe ^ 1, weights) == F(1, 2)
        print(f"cuts n={n}: w={mass}, term={single}, "
              f"active masks={len(by_q[0])}, active weight={len(by_q[0])*single}")


def weighted_trace():
    # Every tuple on four points of length three, including repeats.
    # The two weighted inequalities in repair.md are checked even when
    # the tuple lacks the desired final small-error bound.
    universe = 15
    suppliers = tuple(bits(universe))
    us = subsets(universe, 2)
    active = [universe ^ x for x in suppliers]
    wt = F(1, 2)
    density = {1: F(1, 3), 2: F(1, 3), 4: F(1, 6), 8: F(1, 6)}
    tests = missed_tests = 0
    for xs in product(suppliers, repeat=3):
        def sample(a):
            return sum(1 << j for j, x in enumerate(xs) if x & a)
        for tau in (F(1, 6), F(1, 4), F(1, 3)):
            e = {u: sum(wt for v in us if measure(u & v, density) >= tau
                        and not sample(u & v)) for u in us}
            kappa = sum(wt*e[u] for u in us)
            for a, b in product(active, repeat=2):
                tests += 1
                if not sample(a & b):
                    missed_tests += 1
                    assert measure(a & b, density) <= (3*wt)**2*tau + kappa
            for u, a in product(us, active):
                tests += 1
                if not sample(u & a):
                    missed_tests += 1
                    assert measure(u & a, density) <= 3*wt*tau + e[u]
    print(f"weighted inequalities: {tests} cases, {missed_tests} with missed intersections")


def gap():
    # Exact-size two exclusions on seven positions. The column names
    # repeated by tags and test words have identical incidence.
    n, d = 7, 2
    allx = (1 << n)-1
    exclusions = subsets(allx, d)
    b = (n*n-1).bit_length()
    largest = max(j*comb(n-j, d) for j in range(n+1))
    w = F(len(exclusions)*(n-d), largest)
    assert w == F(21, 4) and comb(6, 3) < len(exclusions)
    assert floor(w/3) == 1 and b == 6
    for s in exclusions:
        for row in bits(allx):
            assert sum(u & s == 0 and bool(u & row) for u in exclusions) == 4*int(not row & s)

    words = [tuple((a*x*x+b0*x+c) % n for x in range(n))
             for a, b0, c in product(range(n), repeat=3)]
    assert len(set(words)) == n**3
    agreement = {}
    for u, v in combinations(words, 2):
        a = sum(1 << j for j in range(n) if u[j] == v[j])
        assert a.bit_count() <= d
        agreement[a] = agreement.get(a, 0)+1
    extension = {a: next(s for s in exclusions if a & s == a) for a in agreement}
    maps = pairs = 0
    for first in range(1 << n):
        cell = max((first, allx ^ first), key=int.bit_count)
        for a, count in agreement.items():
            assert cell & ~extension[a]
            pairs += count
        maps += 1

    # Check separate labels for every legal table triple. The control
    # is constant here. The indexed tag is identical in both tasks.
    table_cases = index_cases = 0
    for s in exclusions:
        live = [j for j in range(n) if not s >> j & 1]
        for g in words:
            for v in words:
                correct = int(v == g)
                if not correct and any(v[j] == g[j] for j in live):
                    continue
                for x in live:
                    label = n*x+v[x]
                    assert label < 2**b
                    i, value = divmod(label, n)
                    assert int(g[i] == value) == correct
                    table_cases += 1
        for x in live:
            for word in range(2**b):
                for j in range(b):
                    assert (word >> j & 1) == int(bool(word & (1 << j)))
                    index_cases += 1
    print(f"gap: w={w}, integral=7, p=1, b={b}, q={(len(words)-1).bit_length()}, "
          f"control={b}, maps={maps}, separated pairs={pairs}, "
          f"table triples={table_cases}, index triples={index_cases}")


if __name__ == "__main__":
    test_lists()
    tiny()
    weighted_trace()
    gap()
