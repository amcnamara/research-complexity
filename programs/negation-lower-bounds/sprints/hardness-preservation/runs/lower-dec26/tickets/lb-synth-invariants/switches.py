"""Finite tests of the projection interface, independent of any game construction."""
from itertools import product
from math import comb

WORDS = list(product((0, 1), repeat=4))
ONE = (1, 1, 0, 0)
TWO = (0, 0, 1, 1)
MISS = (0, 0, 1, 0)
BALANCE = (0, 1, 1, 1)


def cycle(word):
    a, b, c, d = word
    return (a and b) or (c and d)


def anchors(word, special):
    a, b, c, d = word
    if special:
        return ((a, a, b), (c, d, 1))
    return ((a, b, 1), (c, d, 1))


def local_terms(word):
    """Three toy option parts, two choices in each. Conditions on cross edges.
    No within-part edges. Tests only the final three-way conjunctions."""
    u, v, w, z = word
    plus = []
    minus = []
    for a, b, c in product((0, 1), repeat=3):
        plus.append((u if a == b else 0, u if b == c else 0,
                     u if c == a else 0, v))
        minus.append((w if a == b else 0, w if b == c else 0,
                      w if c != a else (z if a == 0 else 0), w))
    return plus, minus


def truth_tables():
    # Two triangles versus a six-cycle, with one missing edge supplied by z.
    terms = {opt: local_terms(opt) for opt in WORDS}
    for opt, balance, code in product(WORDS, repeat=3):
        plus, minus = terms[opt]
        option_ok = any(map(all, plus + minus))
        balance_ok = any(map(all, anchors(balance, True)))
        code_ok = any(map(all, anchors(code, False)))
        assert (option_ok and balance_ok and code_ok) == all(
            map(cycle, (opt, balance, code)))
    print("mixed option, balance and code cycle settings:", len(WORDS)**3)


def counts():
    assert anchors(ONE, True) == anchors(BALANCE, True)[::-1]
    # All codes on a multi-cycle example, without an array or a pebble device.
    seen = set()
    for seq in product((ONE, TWO), repeat=6):
        decoded = []
        for i, pair in enumerate(seq):
            leaves = (2*i+1, 2*i+2)
            deg = tuple(sum(row)+c for row, c in zip(anchors(pair, False), leaves))
            adjusted = [d-c for d, c in zip(deg, leaves)]
            assert abs(adjusted[0]-adjusted[1]) == 2
            decoded.append(int(adjusted[0] < adjusted[1]))
        assert sum(map(sum, (ONE, ONE, *seq))) == sum(map(sum, (MISS, BALANCE, *seq))) == 16
        assert sum(sum(row) for word in seq for row in anchors(word, False)) == 24
        seen.add(tuple(decoded))
    assert len(seen) == 64
    print("distinct codes with balanced weights:", len(seen))


def bounds():
    # Stress vertex and edge slack using l <= bit_length(N), no floating logs.
    for n in (3 * 10**j for j in range(3, 10)):
        v = 2048*n
        N = comb(v, 2)
        l = N.bit_length()
        f = 1022*n
        a = 512*n
        d = (2*n-1).bit_length()
        tags = 2*d
        tagged_leaves = tags*(tags+3)//2
        code_leaves = l*(2*l+1)
        fill = f+l+1
        assert fill + 2*(a+tags+tagged_leaves) + code_leaves < v
        assert a+tags+1 < 600*n
        low = comb(f, 2) + f*256*n
        high = comb(fill+a, 2) + d*a + tagged_leaves + code_leaves
        assert N < 3*low <= 3*high < 2*N
    print("orders tested for vertex and middle-weight slack:", 7)


if __name__ == "__main__":
    truth_tables()
    counts()
    bounds()
