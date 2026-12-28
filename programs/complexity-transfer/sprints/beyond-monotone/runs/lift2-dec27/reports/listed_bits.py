"""Finite controls for the selector supplement. Run with python3 -B listed_bits.py."""
from fractions import Fraction as F
from itertools import combinations, permutations, product

BITS = range(5)
CUBE = list(product((0, 1), repeat=5))
POS = [z for z in CUBE if z in [(1, 1, 0, 0, 0), (0, 0, 1, 1, 1), (1,) * 5]]
NEG = [z for z in CUBE if not any(z) or (sum(z[:2]) == 1 and sum(z[2:]) == 2)]
assert (len(POS), len(NEG)) == (3, 7)


def collisions():
    trees = slices = 0
    for i, left, right in product(BITS, repeat=3):
        def transcript(z):
            return z[i], z[right if z[i] else left]
        assert set(map(transcript, POS)) & set(map(transcript, NEG))
        trees += 1
    for h, i in product(BITS, repeat=2):
        assert {z[i] for z in POS if not z[h]} & {z[i] for z in NEG if not z[h]}
        slices += 1
    # All projections of size at most three, including the empty one.
    cases = chains = 0
    for k in range(4):
        for cols in combinations(BITS, k):
            def proj(z):
                return tuple(z[i] for i in cols)
            pos, neg = set(map(proj, POS)), set(map(proj, NEG))
            cases += 1
            if pos.isdisjoint(neg):
                assert k == 3 and cols[:2] == (0, 1)
                chain = [(0, 0, 0), (0, 0, 1), (1, 0, 1), (1, 1, 1)]
                assert [int(z in pos) for z in chain] == [0, 1, 0, 1]
                assert all(z in pos | neg for z in chain)
                chains += 1
    assert chains == 3
    return trees, slices, cases, chains


def calibration():
    # Pair two positive controls with the uniform negative controls on the same bit.
    # With h=None all six negative controls are available.
    checks = 0
    for h in [None, *BITS]:
        delta = [F(0)] * 5
        for x, prob in [((1, 1, 0, 0, 0), F(2, 5)), ((0, 0, 1, 1, 1), F(3, 5))]:
            ys = [y for y in NEG if any(y) and (h is None or y[h] == x[h])]
            assert ys
            for y in ys:
                for i in BITS:
                    delta[i] += prob * (y[i] - x[i]) / len(ys)
        for i in BITS:
            if h == i:
                expected = 0
            elif h is None:
                expected = F(1, 10) if i < 2 else F(1, 15)
            elif h < 2:
                expected = F(1, 5) if i < 2 else F(1, 15)
            else:
                expected = F(1, 10)
            assert delta[i] == expected
            checks += 1
    return checks


def one_rise():
    def leq(x, y):
        return all(a <= b for a, b in zip(x, y))

    def joined(x):
        return all(x[:2]) or all(x[2:])

    for x in CUBE:
        assert joined(x) == any(leq(p, x) for p in POS)
        assert (not joined(x)) == any(leq(x, n) for n in NEG)
    # The two completions agree on every distinct-probe prefix. Repeats add nothing.
    prefixes = 0
    for path in permutations(BITS):
        seen = {}
        for probe in path:
            completions = [x for x in CUBE if all(x[k] == v for k, v in seen.items())]
            assert {joined(x) for x in completions} == {False, True}
            group = BITS[:2] if probe < 2 else BITS[2:]
            seen[probe] = int(any(k != probe and k not in seen for k in group))
            prefixes += 1
        assert not joined(tuple(seen[i] for i in BITS))
    return len(CUBE), prefixes


def order(qtr, strict):
    j = 4 * qtr
    order = list(range(j))
    if strict:
        first = qtr
        special = [3*qtr-1, qtr, 3*qtr-2, qtr+1]
    else:
        first = qtr-1
        special = [qtr, 2*qtr, 3*qtr-1, qtr-1]
    order[first:3*qtr] = special + [i for i in range(first, 3*qtr) if i not in special]
    assert sorted(order) == list(range(j))
    pivot = [2*x+1 < j for x in order]
    assert sum(b > a for a, b in zip(pivot, pivot[1:])) == (2 if strict else 1)
    return order


def check_index(cuts, expected):
    assert cuts == sorted(cuts, reverse=True)
    assert sum(cuts) == expected
    lo, hi = 0, len(cuts)
    while lo < hi:
        split = (lo + hi + 1) // 2
        if cuts[split-1]:
            lo = split
        else:
            hi = split-1
    assert lo == expected


def bins():
    middle = outside = comparisons = 0
    for qtr, strict in product((4, 8, 16, 32), (False, True)):
        j = 4*qtr
        perm = order(qtr, strict)
        for z in POS + NEG:
            a, b, c, d, e = z
            front = [a | b | c, a | b, a & b] if strict else [a | b, a & b]
            cuts = [1]*qtr + front + [0]*(j-1-qtr-len(front))
            r = qtr + sum(front)
            check_index(cuts, r)
            level = F(2*perm[r]+1, 2*j)
            yes = z in POS
            if strict:
                # Check against the limiting values, including the strict endpoints.
                assert (r-qtr in (1, 3)) == yes
                if yes:
                    assert level <= F(1, 4) + F(3, 2*j)
                else:
                    assert level >= F(3, 4) - F(3, 2*j)
            else:
                score = F(1, 4) + F(c+d+e, 6)
                assert (score >= level) == yes
                assert (r == qtr+2 or (r == qtr and c+d+e >= 2)) == yes
            middle += 1
        # Quarter endpoints, exact bin boundaries, midpoint ties and interior scores.
        den = 4*j
        for top in (False, True):
            region = range(3*j, den+1) if top else range(j+1)
            for q in region:
                cuts = [int((top or j*q >= i*den) if i < qtr else
                            top if i <= 3*qtr else (top and j*q >= i*den))
                        for i in range(1, j)]
                rank = min(j-1 if top else qtr-1, j*q//den)
                check_index(cuts, rank)
                threshold = (2*perm[rank]+1)*den
                assert abs(threshold - 2*j*q) <= (1 if strict else 3)*den
                outside += 1
                for p in region:
                    if 2*j*abs(p-q) > 3*den:
                        assert (2*j*p >= threshold) == (p > q)
                        comparisons += 1
    return middle, outside, comparisons


if __name__ == "__main__":
    print("two-read trees, sliced pairs, projections, chains", collisions())
    print("calibration coordinates", calibration())
    print("monotone extension, unfinished prefixes", one_rise())
    print("middle, outside, signed comparisons", bins())
