"""Finite checks of (6), (8)–(10) and the positive carry implementation."""
from itertools import combinations, product
from math import comb


def positive(a, b):
    """Exact sign of a + b*sqrt(2), for integers a,b."""
    if b == 0:
        return a > 0
    if b > 0:
        return a >= 0 or 2*b*b > a*a
    return a > 0 and a*a > 2*b*b


def carry(bits, weights, threshold):
    """Unary carry columns. Sorting gives all thresholds of the count."""
    length = max(max(weights), threshold).bit_length()
    constant = (1 << length) - threshold
    incoming = []
    for column in range(length):
        wires = [b for b, w in zip(bits, weights) if (w >> column) & 1]
        wires.append((constant >> column) & 1)
        wires.extend(incoming)
        incoming = sorted(wires, reverse=True)[1::2]
        assert len(incoming) <= len(bits)+1
    return bool(incoming and incoming[0])


def near_cut():
    # For N=3, b_N=5/6. The weights have numerators
    # 3u, 2u + z sqrt(2), u - z sqrt(2), over 6u, for z=-1,0,1.
    u = 1 << 160
    table = {}
    for z in (-1, 0, 1):
        for bits in product((0, 1), repeat=3):
            a, b, c = bits
            winner = positive((3*a+2*b+c-5)*u, z*(b-c))
            table[z, bits] = winner
            # The integer cut changes at the tie.
            integers = [1, 1, 0] if z == 1 else [1, 1, 1]
            assert winner == carry(bits, integers, sum(integers))
    assert [table[z, (1, 1, 0)] for z in (-1, 0, 1)] == [False, False, True]
    print("exact algebraic threshold cases", len(table))
    return table


def block(table):
    # Each row is an atom. Six columns are the three positive pair
    # indicators followed by the three negative indicators. The bound
    # for each row is Q + floor(N^2/4) = 5.
    masks = [x for x in product((0, 1), repeat=6) if sum(x) <= 5]
    count = always_accept = must_reject = 0
    for rows in product(masks, repeat=3):
        cols = list(zip(*rows))
        for z in (-1, 0, 1):
            low = all(table[z, col] for col in cols[:3])
            high = all(table[z, col] for col in cols[3:])
            assert not (low and high)
            count += 1
            always_accept += low
            must_reject += high
    assert always_accept == must_reject > 0
    print("weighted coverage cases, all low cuts pass, all high cuts pass",
          count, always_accept, must_reject)


def balanced():
    # Equality can occur on every pair and both signs at once.
    for n in range(3, 15):
        pairs = list(combinations(range(n), 2))
        q = len(pairs)
        total = [0]*(2*q)
        rows = 0
        for side in combinations(range(n), n//2):
            a = set(side)
            b = set(range(n)) - a
            for u, v in ((a, b), (b, a)):
                bits = [int(i in s or j in s) for s in (u, v) for i, j in pairs]
                assert sum(bits) == q + n*n//4
                total = [x+y for x, y in zip(total, bits)]
                rows += 1
        assert all(2*q*z == rows*(q+n*n//4) for z in total)
    print("balanced equalities, lengths 3..14")


def large_integer():
    weights = [(1 << (89+i*13)) + 177*i**4 + 13 for i in range(8)]
    cases = 0
    for length in [3, 5, 6, 11, 25, 64]:
        q = comb(length, 2)
        numerator = (q + length*length//4)*sum(weights)
        threshold = numerator//(2*q) + 1
        for bits in product((0, 1), repeat=len(weights)):
            direct = 2*q*sum(a*b for a, b in zip(weights, bits)) > numerator
            assert carry(bits, weights, threshold) == direct
            cases += 1
    print("large integer carry cases", cases)


if __name__ == "__main__":
    balanced()
    block(near_cut())
    large_integer()
