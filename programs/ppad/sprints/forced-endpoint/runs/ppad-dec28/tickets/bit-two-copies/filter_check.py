"""Finite tests of the filter and rectangle steps in filter.md.

Labels 0..7 occur once on a 3 by 3 grid with the last cell removed.
The small instance tests cancellation and support, not the asymptotic net.
"""
from itertools import product


def filters():
    # Every map from the eight cells to four filter values.
    count = 0
    for labels in product(range(4), repeat=8):
        seen = {}
        for c, z in enumerate(labels):
            if z in seen:
                d = seen[z]
                break
            seen[z] = c
        else:
            raise AssertionError("injective filter")
        # The demanded colour is d. An opposite sign is legal at c.
        w = [int(j == d)-int(j == c) for j in range(9)]
        assert all(w[j] == 0 for j in range(8) if labels[j] != z)
        assert w[8] == 0 and w[d] == 1 and d != c
        # Frobenius squared bounds spectral norm squared.
        assert sum(v*v for v in w)**2 <= 3**3
        count += 1
    return count


def rectangles():
    # One fibre contains the 2 by 2 corner. All its cells but (1,1)
    # have the correct colour in this second example. The same signed
    # matrix is used twice. Its two nonzero rows are orthogonal.
    one = [[1, 1, 0], [1, -1, 0], [0, 0, 0]]
    pairs = list(product(range(3), repeat=2))
    positive = negative = bad = good = 0
    for i, (r, s) in enumerate(pairs):
        for j, (c, d) in enumerate(pairs):
            u, v = one[r][c], one[s][d]
            bit = 1 << (9*i+j)
            if u*v == 1:
                positive |= bit
            if u*v == -1:
                negative |= bit
            if u and v and (u < 0 or v < 0):
                bad |= bit
            if u == v == 1:
                good |= bit
    assert bad & positive  # A pair of wrong demands can have positive product.
    assert positive.bit_count() == 10 and negative.bit_count() == 6
    # Masks of all row sets and all column sets on the product grid.
    rows = [sum(511 << (9*i) for i in range(9) if (a >> i) & 1)
            for a in range(512)]
    cols = [sum(b << (9*j) for j in range(9)) for b in range(512)]
    sound = largest = 0
    for x in rows:
        for y in cols:
            rect = x & y
            signed = (rect & positive).bit_count()-(rect & negative).bit_count()
            # The tensor has spectral norm 2, square the rectangle estimate.
            assert signed*signed <= 4*rect.bit_count()
            if rect & bad:
                continue
            count = (rect & good).bit_count()
            assert signed == count
            sound += 1
            largest = max(largest, count)
    return sound, largest


if __name__ == "__main__":
    print("four-value filters", filters())
    print("sound rectangles and largest true intersection", rectangles())
