"""Tiny exhaustive controls for the positive tensor-product decoder."""
from functools import lru_cache
from itertools import combinations, product

# A small instance of the lemma. Each line encodes two bits into six
# with distance four, and the component decoder demands five matches.
forms = (1, 2, 3) * 2
code = [tuple(1 << ((m & f).bit_count() % 2) for f in forms) for m in range(4)]
assert min(sum(u != v for u, v in zip(x, y)) for x, y in combinations(code, 2)) == 4


@lru_cache(None)
def line(row):
    out = [0, 0]
    for m, word in enumerate(code):
        if sum(bool(x & y) for x, y in zip(row, word)) >= 5:
            for i in (0, 1):
                out[i] |= 1 << (m >> i & 1)
    return tuple(out)


def encode(bits):
    top = code[bits[0] + 2 * bits[1]]
    bottom = code[bits[2] + 2 * bits[3]]
    return tuple(code[(x >> 1) + 2 * (y >> 1)][j]
                 for j in range(6) for x, y in zip(top, bottom))


def recover(word):
    cols = [line(tuple(word[i::6])) for i in range(6)]
    return line(tuple(x for x, _ in cols)) + line(tuple(y for _, y in cols))


def damage(word, indices, forced):
    seq = list(word)
    for i in indices:
        seq[i] = forced
    return tuple(seq)


upper = exact = triples = 0
for bits in product(range(2), repeat=2):
    true = tuple(1 << b for b in bits)
    ideal = code[bits[0] + 2 * bits[1]]
    for row in product(range(4), repeat=6):
        if sum(bool(x & ~y) for x, y in zip(row, ideal)) < 2:
            assert all(x & ~y == 0 for x, y in zip(line(row), true))
            upper += 1
        if sum(x != y for x, y in zip(row, ideal)) < 2:
            assert line(row) == true
            exact += 1

# On each set of three arbitrary bad senders, use the smallest and largest
# possible replies. Monotonicity sandwiches every other pattern.
for bits in product(range(2), repeat=4):
    true = tuple(1 << b for b in bits)
    word = encode(bits)
    for errors in combinations(range(36), 3):
        assert recover(damage(word, errors, 0)) == true
        assert recover(damage(word, errors, 3)) == true
        triples += 1

# Four failures concentrated on a 2 by 2 rectangle can erase everything.
zero = encode((0, 0, 0, 0))
assert recover(damage(zero, (0, 1, 6, 7), 0)) == (0, 0, 0, 0)
# On a version that simply repeats each of the two bits three times,
# the same five-match rule tolerates one fault but loses the 4-distance.
print("line subsets", upper, "exact", exact, "three-fault cases", triples,
      "four erasures can kill the output")
