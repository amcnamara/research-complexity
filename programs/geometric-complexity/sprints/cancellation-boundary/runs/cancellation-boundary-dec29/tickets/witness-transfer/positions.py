"""All four-layer common summand placements and row advice depths."""
from itertools import combinations, product

from squares import BITS, LABELS, report

M = 4
WORDS = tuple(product(BITS, repeat=M))
COLS = tuple(product(WORDS, repeat=2))


def affine_data(mask, k):
    seen = 0
    positions = []
    for i, added in enumerate(mask):
        if not added:
            seen += 1
        positions.append("copy" if added else "fixed" if seen <= k else "store")
    return tuple(positions)


def count(states):
    unknown, total = 0, 0
    for kind in states:
        unknown += kind == "store"
        total += 2**unknown
    return total


def check_gram(mask, k, kinds):
    # Test the group with fixed advice bits all one. The P copy is zero.
    coefficients = set()
    for x in WORDS:
        if any(bit != int(kind == "fixed") for bit, kind in zip(x, kinds, strict=True)
               if kind != "store"):
            continue
        for i in range(1, M+1):
            coefficients.add((x[:i], i))
    assert len(coefficients) == count(kinds)
    matrix = []
    for x, i in coefficients:
        matrix.append([(-1)**(sum(t[:i])+sum(a*b for a, b in zip(x, s[:i], strict=True)))
                       for s, t in COLS])
    for j, row in enumerate(matrix):
        for other in matrix[:j]:
            assert sum(a*b for a, b in zip(row, other, strict=True)) == 0
    # Every larger group contains a subset of the minimum permitted size.
    d = M - sum(mask)
    shifts = [d - (i - sum(mask[:i])) for i in range(1, M+1)]
    groups = 0
    for subset in combinations(range(2**d), 2**(d-k)):
        length = sum(len({x >> j for x in subset}) for j in shifts)
        assert length >= len(matrix)
        groups += 1
    return len(matrix), groups


def test_exchange():
    # The first factor receives the added vertex, the extra copy the old one.
    for p, q in product(LABELS, repeat=2):
        a = report(p)
        b = report((*q[:4], 0, 0))
        c = report((*q[:4], *p[4:]))
        d = report((*p[:4], 0, 0))
        assert tuple(x+y for x, y in zip(a, b, strict=True)) == tuple(
            x+y for x, y in zip(c, d, strict=True))
    print("local switch of summands", len(LABELS)**2)


def test_routes(mask, kinds):
    # b,v are effective letters after exchanging the added copies.
    trials = 0
    for b, v, s, t in product(WORDS, repeat=4):
        direct_u = direct_v = record_u = record_v = 0
        known_u = unknown_v = 0
        # Integer masses in half units for the reset transfer.
        previous = (2, 0)
        mixed = False
        error = 0
        for i in range(M):
            switch_u = t[i] ^ (b[i] & v[i])
            switch_v = t[i] ^ (b[i] & s[i])
            direct_u ^= switch_u
            direct_v ^= switch_v
            record_u ^= switch_u if mask[i] else t[i]
            known_u ^= 0 if mask[i] else b[i] & v[i]
            store = kinds[i] == "store"
            record_v ^= t[i] if store else switch_v
            unknown_v ^= b[i] & s[i] if store else 0
            assert record_u ^ known_u == direct_u
            assert record_v ^ unknown_v == direct_v
            if not mixed and store and b[i]:
                assert sum(previous) == 2
                # Each s choice is sent from the unique physical source.
                previous = (1, 1)
                error += abs(1 - 2*s[i])
                mixed = True
            elif switch_v:
                previous = previous[::-1]
            if mixed:
                assert previous == (1, 1)
            else:
                assert previous[record_v] == 2
        assert error <= 1
        trials += 1
    return trials


if __name__ == "__main__":
    test_exchange()
    grams = trials = cases = groups = 0
    for mask in WORDS:
        costs = []
        for k in range(M-sum(mask)+1):
            kinds = affine_data(mask, k)
            costs.append(count(kinds))
            row_count, group_count = check_gram(mask, k, kinds)
            grams += row_count
            groups += group_count
            trials += test_routes(mask, kinds)
            cases += 1
        assert costs[-1] == M
        assert costs == sorted(costs, reverse=True)
        if sum(mask) == 2:
            print("".join(map(str, mask)), costs)
    print("row subsets", groups)
    print("placements and advice depths, orthogonal rows, routing tests", cases, grams, trials)
