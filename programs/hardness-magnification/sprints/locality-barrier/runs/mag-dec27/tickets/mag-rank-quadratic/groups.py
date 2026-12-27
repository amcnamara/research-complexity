"""Structural replays of the grouped argument on small unconstrained words."""
from itertools import product


def bit(x, i):
    return (x >> i) & 1


def moment():
    points = range(8)
    for word in range(256):
        signs = [1-2*bit(word, i) for i in points]
        coeff = [sum(s * (-1)**((v & z).bit_count()) for z, s in enumerate(signs))
                 for v in points]
        corr = sum(signs[a]*signs[b]*signs[c]*signs[a ^ b ^ c]
                   for a, b, c in product(points, repeat=3))
        assert 8*corr == sum(x**4 for x in coeff)
        assert 8*corr <= max(x*x for x in coeff) * 64
        # The nearest affine distance fraction is at most flag failure probability.
        assert (8-max(map(abs, coeff)))*64 <= 8**3-corr
    print("fourth moment and proximity for all 256 three-bit functions")


def nearest():
    # A length-seven linear map of distance four. Columns may be tied.
    code = [sum(((a & z).bit_count() & 1) << (z-1) for z in range(1, 8))
            for a in range(8)]
    count = ties = 0
    for y in range(128):
        ds = [(y ^ c).bit_count() for c in code]
        for j, d in enumerate(ds):
            if d != min(ds):
                continue
            ties += int(ds.count(d) > 1)
            for i, x in enumerate(code):
                count += 1
                h = (x ^ y).bit_count()
                assert h >= 2*(i != j)
                # Each vote block has eight positions, row margin two and cut four.
                # Choose tight counts on both sides. Test the two nonnegative splits.
                loss = slack = 0
                for u in range(7):
                    a = 6 if bit(x, u) else 2
                    b = 4 if bit(y, u) else 3
                    loss += abs(a-b)
                    if bit(x, u) == bit(y, u):
                        slack += abs(a-b)
                    elif bit(x, u):
                        assert a >= 6 and b <= 4
                        slack += a-6+4-b
                    else:
                        assert b >= 4 and a <= 2
                        slack += b-4+2-a
                extra = 2*h-4*(i != j)
                assert extra >= 0 and loss-4*(i != j) == slack+extra
    assert ties
    print(count, "row and nearest column choices,", ties, "tied column choices")


def compatibility():
    # Exhaust all small trees as Boolean functions of three coordinates.
    # A direction with small influence can never receive a wrong mixed bit
    # from the other endpoint when that endpoint has an affine derivative.
    total = 0
    for tree in range(256):
        derivatives = [sum((bit(tree, z) ^ bit(tree, z ^ (1 << i))) << z
                           for z in range(8)) for i in range(3)]
        for i, f in enumerate(derivatives):
            slopes = [bit(f, 0) ^ bit(f, 1 << j) for j in range(3)]
            affine = sum((bit(f, 0) ^ sum(bit(z, j)*s for j, s in enumerate(slopes)) % 2)
                         << z for z in range(8))
            if f != affine:
                continue
            for j, s in enumerate(slopes):
                if s:
                    assert i != j and 2*derivatives[j].bit_count() >= 8
                    total += 1
    print(total, "nonzero inferred slopes with exceptional opposite endpoint")


def products():
    # A single off-diagonal piece with two coordinates on either side.
    # An oriented label word carries both coefficients pointing to the other side.
    table = {}
    for i, j in product(range(2), range(2, 4)):
        table[i, j] = sum((bit(z, i) & bit(z, j)) << z for z in range(16))

    def contributions(flags, words):
        stars = [0]*4
        for i, j in table:
            if bit(flags, i):
                if bit(words, 2*i+j-2):
                    stars[i] ^= table[i, j]
            elif bit(flags, j) and bit(words, 2*j+i):
                stars[j] ^= table[i, j]
        return stars

    def xor(stars):
        return stars[0] ^ stars[1] ^ stars[2] ^ stars[3]

    # Every flag pair and every vector of directed word differences.
    tested = 0
    for a, b, delta in product(range(16), range(16), range(256)):
        base = (37*delta+11*a+23*b) % 256
        u = contributions(a, base)
        v = contributions(b, base ^ delta)
        fd = (a ^ b).bit_count()
        word_diff = [int(bit(a & b, i) and ((delta >> (2*i)) & 3) != 0)
                     for i in range(4)]
        D = fd+sum(word_diff)
        g = (xor(u) ^ xor(v)).bit_count()
        if fd:
            agreement = sum(bit(xor(u), j) == bit(xor(v), j) for j in range(16))
            slack = 16*(fd-1)+16*sum(word_diff)+agreement
        else:
            running = slack = 0
            for i in range(4):
                diff = u[i] ^ v[i]
                row_term = 16*word_diff[i]-diff.bit_count()
                assert row_term >= 0
                slack += row_term+2*(running & diff).bit_count()
                running ^= diff
        assert slack == 16*D-g >= 0
        tested += 1
    print(tested, "piece tests across all local flag pairs and directed word differences")


def large_parameters():
    # Keep the large quantities as integer inequalities, with N canceled.
    C = 256
    pieces = C*(C+1)//2
    K = (1 << 35)*pieces  # M >= 2^-31 N/n and t >= nb/16
    for b in (1 << 74, 1 << 80, 1 << 104):
        grid = b//(512*K)
        assert grid > 1 and 128*K*(grid-1) < b and 128*K < b
        # m L >= M/(2 C), so the grouped word pays at least M/(64 C).
        assert 64*C*K <= b
    print("large-gap inequalities after canceling N at three logarithmic lengths")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions require normal Python mode.")
    moment()
    nearest()
    compatibility()
    products()
    large_parameters()
