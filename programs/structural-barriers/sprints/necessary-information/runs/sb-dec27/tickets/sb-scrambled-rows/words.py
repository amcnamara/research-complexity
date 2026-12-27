"""Exact small examples for the complete-word decoder.

Finite parameters test the two interfaces, not the asymptotic inequalities.
The toy spectral calculation uses integer numerators throughout.
"""

from itertools import combinations, product

a = 8
m = 1 << a
n = a-1
q = 1 << n
w = a*a
c = a+1+w


def bit(v, i):
    return (v >> i) & 1


def word(x, side, width):
    # Each data coordinate on the first half uses at most one digit
    # besides parity. On the other half give all columns distinct singletons.
    if x >= q:
        return 1 << (x-q) if x-q < w else 0
    parity = (x.bit_count() ^ side) & 1
    out = 0
    for j in range(w):
        d = bit(x, (j-1) % n)
        if j >= width:
            v = d
        elif j == 0:
            v = parity
        elif j <= n:
            v = d & parity
        elif j <= 2*n:
            v = d ^ parity
        else:
            v = d | parity
        out |= v << j
    return out


def rows(side, width):
    return tuple(word(x, side, width) for x in range(m))


def answer(T, x, z):
    if z < a:
        return bit(x, a-1-z)
    if z == a:
        return 0
    return bit(T[x], z-a-1)


def columns(T):
    vec = [sum(answer(T, x, z) << x for x in range(m)) for z in range(c)]
    full = (1 << m)-1
    assert len({min(u, u ^ full) for u in vec}) == c
    return vec


def profile(A, B, width):
    left, right = columns(A), columns(B)
    assert sum(u != v for u, v in zip(left, right)) == width
    # All-ones counts imply all patterns by inclusion-exclusion.
    full = (1 << m)-1

    def counts(T, J):
        ones = zeros = full
        for j in J:
            ones &= T[j]
            zeros &= ~T[j]
        return ones.bit_count(), ones.bit_count() + zeros.bit_count()

    checked = 0
    for r in range(1+a//2):
        for J in combinations(range(c), r):
            assert counts(left, J) == counts(right, J)
            checked += 1
    print("changed columns, named sets (base and doubled)", width, checked)


def sampled(x):
    # A fixed 3/4 sample, omitting the intersection of two odd parity tests.
    # This choice keeps the average of every polynomial of degree at most two.
    return not ((x & 7).bit_count() % 2 and (x & 56).bit_count() % 2)


def character(mask, x):
    return (-1)**((mask & x).bit_count())


def test_decoders(width):
    tables = [rows(side, width) for side in range(2)]
    profile(*tables, width)
    assert [x for x in range(m) if tables[0][x] != tables[1][x]] == list(range(q))
    dictionary = {y: (tables[0][y], tables[1][y]) for y in range(q) if sampled(y)}
    assert len(dictionary)*4 == 3*q
    # For the first half, testing the parity bit and an output gives
    # a signed component supported on levels n and n-1. Use K=I, U=1.
    masks = [i for i in range(q) if i.bit_count() >= n-1]
    E = [sum(character(i, y) for i in masks) for y in range(q)]  # q times E
    assert sum(v*v for v in E) == q*len(masks)
    correct = faulty = voted = reversals = 0
    for x, side in product(range(q), range(2)):
        wanted = tables[side][x]
        test_value = bit(wanted, 0)
        sign = 2*side-1
        # Representatives from distance one. Match the distinguishing bit.
        choices = []
        for j in range(n):
            y = x ^ (1 << j)
            if y in dictionary:
                row_side = int(bit(dictionary[y][0], 0) != test_value)
                choices.append((y, row_side))
                reversals += row_side != side
        assert len(choices) >= 4
        # Select by weighted mistakes in preparation. Prediction uses only
        # the recorded choices and the shared sample, including common bits.
        weights = [1]*w
        votes = []
        for _ in range(65):
            def loss(key):
                y, i = key
                err = dictionary[y][i] ^ wanted
                return sum(wt*bit(err, j) for j, wt in enumerate(weights))
            pair = min(choices, key=loss)
            assert 4*loss(pair) <= sum(weights)
            y, i = pair
            votes.append((x ^ y, i))
            for j in range(w):
                weights[j] *= 1 + bit(dictionary[y][i] ^ wanted, j)
        for j in range(w):
            ones = sum(bit(dictionary[x ^ flips][i], j) for flips, i in votes)
            assert int(2*ones > len(votes)) == bit(wanted, j)
            voted += 1

            def entry(y, pair):
                return sum((2*i-1)*bit(value, j) for i, value in enumerate(pair)
                           if bit(value, 0) == test_value)
            direct = sum(E[x ^ y] * entry(y, (tables[0][y], tables[1][y])) for y in range(q))
            numerator = sum(E[x ^ y]*entry(y, pair) for y, pair in dictionary.items())
            assert direct == q*sign*bit(wanted, j)
            assert 4*numerator == 3*direct
            assert int(8*sign*numerator > 3*q) == bit(wanted, j)
            correct += 1
            # An unbalanced sample of the same size need not work.
            poor = sum(E[x ^ y]*entry(y, (tables[0][y], tables[1][y]))
                       for y in range(3*q//4))
            faulty += int(8*sign*poor > 3*q) != bit(wanted, j)
    assert faulty > 0
    print("sample pairs, sum bits, vote bits, other-side candidates, bad sample errors",
          len(dictionary), correct, voted, reversals, faulty)


def radial():
    # A second toy calculation with genuinely off-diagonal K=(I+H)^2/(1+n).
    # The cutoff 2 allows one additional test, one output and U=1-r.
    # Every component depends on parity times at most three free digits.
    A, B = rows(0, 22), rows(1, 22)
    K = [sum(character(i, y)*(1+n-2*i.bit_count())**2 for i in range(q))
         for y in range(q)]
    E = [sum(character(i, y)*(1+n-2*i.bit_count())**2 for i in range(q)
             if i.bit_count() > 2) for y in range(q)]
    assert K[0] == (1+n)*q and K[3] != 0 and K[7] == 0
    tested = 0
    for x, side in product(range(q), range(2)):
        v = (A, B)[side][x]
        mask = 1 | (1 << (x % (w-1)+1))
        for j in range(w):
            diff = 0
            for y in range(q):
                r = x ^ y
                g = (bit(B[y], j)*((v ^ B[y]) & mask == 0)
                     - bit(A[y], j)*((v ^ A[y]) & mask == 0))
                diff += (K[r]-E[r])*(1-r.bit_count())*g
            assert not diff
            tested += 1
    print("off-diagonal signed identities with row-specific tests", tested)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for width in (8, 22):
        test_decoders(width)
    radial()
