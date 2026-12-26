"""Finite exact tests of the two hand calculations in drift.md. No seed parameters."""
from itertools import combinations, combinations_with_replacement, product
from fractions import Fraction as F


def row_cases():
    # Select terms by first or last fit. Empty lists give alpha = 0.
    # The negative base law is independent with density 3/4.
    m, k, q = 5, 2, F(3, 4)
    tau, z = F(k, m), 1 / q - 1
    universe = range(1 << m)
    ys = [x for x in universe if x.bit_count() == k]
    assert all(sum(a & x == a for x in ys) <= len(ys) * tau ** a.bit_count()
               for a in universe)
    pn = [q ** x.bit_count() * (1 - q) ** (m - x.bit_count()) for x in universe]
    assert sum(pn) == 1
    # All families of pairs with optional singleton terms, removing supersets.
    cases = admitted = repeated = 0
    for chosen in universe:
        singles = [1 << i for i in range(m) if (1 << i) & chosen]
        pairs = [x for x in ys if not x & chosen]
        for mask in product([False, True], repeat=len(pairs)):
            terms = singles + [x for x, use in zip(pairs, mask) if use]
            beta = sum(pn[x] for x in universe if any(t & x == t for t in terms))
            for order in (terms, terms[::-1]):
                rows = [t for x in ys if (t := next((s for s in order if s & x == s), 0))]
                alpha = F(len(rows), len(ys))
                # Direct integration and overlap expansion of E[W^2].
                vals = [sum(q ** -t.bit_count() for t in rows if t & x == t) * F(1, len(ys))
                        for x in universe]
                assert sum(p * w for p, w in zip(pn, vals)) == alpha
                second = sum(p * w**2 for p, w in zip(pn, vals))
                via_rows = [sum(q ** -(t & s).bit_count() for s in rows) / len(ys)
                            for t in rows]
                bounds = [alpha + (1 + z * tau) ** t.bit_count() - 1 for t in rows]
                assert all(a <= b for a, b in zip(via_rows, bounds))
                assert sum(via_rows, F(0)) / len(ys) == second
                assert 2 * alpha <= second + beta
                if max(bounds, default=0) <= 1:
                    assert second <= alpha <= beta
                    admitted += 1
                    repeated += len(rows) != len(set(rows))
                cases += 1
    # A spread bound without the row condition cannot force dominance.
    # A uniform singleton hits a fixed singleton with probability 1/5.
    tiny_q = F(1, 8)
    assert tiny_q < F(1, m)
    assert F(1, m) + (1 / tiny_q - 1) * F(1, m) > 1
    return cases, admitted, repeated


def shifts():
    checked = sharp = 0
    for m in range(1, 9):
        measures = list(combinations_with_replacement(range(m + 1), 3))
        for e in range(1, m + 2):
            def tails(law, offset):
                return tuple(sum(i < j + offset for j in law) for i in range(m + e))

            no = [(sum(z), tails(z, 0)) for z in measures]
            for y in measures:
                pos = tails(y, e)
                assert sum(pos) == sum(y) + 3 * e
                for sw, neg in no:
                    err = max(0, max(a - b for a, b in zip(pos, neg)))
                    # TV and gaps are in thirds.
                    lhs = sw - sum(y)
                    rhs = 3 * e - (m + e) * err
                    assert sum(neg) == sw and lhs >= rhs
                    sharp += lhs == rhs
                    checked += 1
    return checked, sharp


def capacity():
    # Every subset of links, including nonconsecutive marked links.
    cases = sharp = 0
    for path in product(range(5), repeat=5):
        steps = [b - a for a, b in zip(path, path[1:])]
        for k in range(1, 5):
            for marks in combinations(range(4), k):
                D = min(steps[i] for i in marks)
                if D <= 0:
                    continue
                E = max([0] + [-steps[i] for i in range(4) if i not in marks])
                assert k * D <= 4 + (4 - k) * E
                sharp += k * D == 4 + (4 - k) * E
                cases += 1
    return cases, sharp


if __name__ == "__main__":
    print("rows, admitted, with repeated witnesses", row_cases())
    print("shifts, equalities", shifts())
    print("marked lists, equalities", capacity())
