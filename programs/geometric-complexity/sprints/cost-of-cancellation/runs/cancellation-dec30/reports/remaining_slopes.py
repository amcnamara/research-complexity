"""Exact small checks for remaining slopes. Python 3, no external packages."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product


def basis(rows):
    """Echelon basis with pivots ordered by coordinate."""
    pivots = {}
    for row in rows:
        v = list(map(Fraction, row))
        for j in range(len(v)):
            if v[j] == 0:
                continue
            if j not in pivots:
                pivots[j] = [a / v[j] for a in v]
                break
            v = [a - v[j] * b for a, b in zip(v, pivots[j])]
    return [pivots[k] for k in sorted(pivots)]


def leading(rows):
    b = basis(rows)
    blocks = []
    for k in (0, 2, 4):
        cols = [v[k:k+2] for v in b if all(not x for x in v[:k])]
        blocks.append(basis(cols))
    assert sum(map(len, blocks)) == len(b)
    return blocks


def test_blocks():
    # The diagonal line has a nonzero projection in every block.
    diagonal = [(1, 0, 1, 0, 1, 0)]
    assert list(map(len, leading(diagonal))) == [1, 0, 0]
    checked = 0
    for first, second in combinations(list(product((0, 1), repeat=6))[1:], 2):
        extra = first[1:] + first[:1]
        w = [first, second, extra]
        b0, b = leading(w[:2]), leading(w)
        increases = [len(y)-len(x) for x, y in zip(b0, b)]
        assert min(increases) >= 0 and sum(increases) <= 1
        # For each block choose a local space avoiding the leading space.
        direct = []
        for i, block in enumerate(b):
            options = [(1, 0), (0, 1)]
            for v in options:
                if len(basis(block + [v])) > len(block):
                    direct.append((0,)*(2*i) + v + (0,)*(4-2*i))
                    break
        assert len(basis(w + direct)) == len(basis(w)) + len(direct)
        checked += 1
    return checked


def test_modes():
    # Two flags per side, two common bits. The nonempty data positions
    # can coincide across flags on the same side. Empty groups are allowed.
    labels = list(product(range(2), range(2), range(2)))
    pairs = list(combinations(range(20), 2))
    formal = list(combinations_with_replacement(labels, 2))
    verified = losses = 0
    for shift in range(9):
        def group(side, flag, pos):
            included = {2*(2*flag+pos), 8+pos}
            if shift < 4 or (flag, pos) != (1, 1):
                included.add(2*(2*flag+pos)+1)
            if shift >= 6 and (side, flag, pos) == (0, 1, 1):
                included.clear()
            if shift >= 8 and side == 1:
                included = {pos}
            return tuple(int(k//10 == side and k % 10 in included)
                         for k in range(20))

        def apply(x, y):
            return [x[v]*y[w] + x[w]*y[v] for v, w in pairs]

        products = [apply(group(*a), group(*b)) for a, b in formal]
        modes = []
        for a, b in product(range(2), repeat=2):
            vectors = [tuple(x+y for x, y in zip(group(0, a, i), group(1, b, i)))
                       for i in range(2)]
            assert max(map(max, vectors)) <= 1
            for i, j in combinations_with_replacement(range(2), 2):
                row = apply(vectors[i], vectors[j])
                modes.append([c//2 for c in row] if i == j else row)
        assert len(modes) == 12
        # A private coordinate per mode reading makes the total map onto.
        with_private = [v + [int(i == j) for j in range(len(modes))]
                        for i, v in enumerate(modes)]
        assert len(basis(with_private)) == 12
        for z0 in range(15):
            omitted = (17*z0+shift) % len(pairs)
            # Test a non-coordinate restriction by identifying two prices.
            def restrict(rows):
                out = []
                for v in rows:
                    z = v.copy()
                    z[(omitted+1) % len(pairs)] -= z[omitted]
                    del z[omitted]
                    out.append(z)
                return out
            deficit = 12-len(basis(restrict(modes)))
            assert deficit <= len(products)-len(basis(restrict(products)))
            losses += int(deficit > 0)
            verified += 1
    assert 0 < losses < verified
    return verified, losses


if __name__ == "__main__":
    print("leading spaces", test_blocks(), "mode tests and positive deficits", test_modes())
