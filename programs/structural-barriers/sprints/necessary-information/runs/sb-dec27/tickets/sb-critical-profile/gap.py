"""Paired-slot and header logic of the two readers at small parameters.

The profile test uses seven high and three low digits at order two. These
constants test the logic, not the large-parameter counting inequality.
"""
from itertools import combinations
from random import Random

a, b, r = 10, 7, 3
w = a*a
m, h, c = 1 << a, 1 << (a-b), a+1+w
N = 4*c + 5*m
rng = Random(35791)


def active(x, z, offsets):
    mask = (7, 3, 6)[z]
    return ((x & mask).bit_count() + (offsets[x//h] >> z)) & 1


def fixed(x, z):
    # Physical column order after active columns. Digits, zero, indicators.
    if z < a:
        return (x >> (a-z-1)) & 1
    return int(z > a and x//h == z-a-1)


def columns(offsets):
    return [bytes(active(x, z, offsets) if z < r else fixed(x, z-r)
                  for x in range(m)) for z in range(c)]


def profile(table):
    ones = (1 << m)-1
    masks = [sum(value << i for i, value in enumerate(row)) for row in table]
    assert len({min(v, ones ^ v) for v in masks}) == c
    counts = []
    for size in range(3):
        for indices in combinations(range(c), size):
            pos = neg = ones
            for j in indices:
                pos &= masks[j]
                neg &= ~masks[j]
            counts.append((pos.bit_count(), pos.bit_count()+neg.bit_count()))
    return counts


class Invalid(Exception):
    pass


def read_pair(bits):
    # Four physical slots in one base name. Each sign is next to its mate.
    x = next(bits)
    if x != next(bits):
        raise Invalid
    y = next(bits)
    if y != next(bits) or x and y:
        raise Invalid
    return 0 if x else 1 if y else None


def locate(bits, count):
    result = None
    for remaining in range(count, 0, -1):
        sign = read_pair(bits)
        if sign is not None:
            if result is not None:
                raise Invalid
            result = count-remaining, sign
    if result is None:
        raise Invalid
    return result


def finish(bits, required):
    for _ in range(m):
        required ^= next(bits)
    return required == 0 and next(bits, None) is None


def repeated(bits, low):
    try:
        z, beta = locate(bits, c)
        x, alpha = locate(bits, m)
        value = low[z][x % h] if z < r else fixed(x, z-r)
        return finish(bits, value ^ alpha ^ beta)
    except (Invalid, StopIteration):
        return False


def strips(bits, tape):
    try:
        for column, remaining_slots in tape:
            beta = read_pair(bits)
            if beta is None:
                # Paused input while walking the full strip.
                for _ in column:
                    pass
                continue
            for _ in range(remaining_slots):
                if next(bits):
                    raise Invalid
            result = None
            for value in column:
                alpha = read_pair(bits)
                if alpha is not None:
                    if result is not None:
                        raise Invalid
                    result = value ^ alpha ^ beta
            if result is None:
                raise Invalid
            return finish(bits, result)
        z, beta = locate(bits, c-r)
        x, alpha = locate(bits, m)
        return finish(bits, fixed(x, z) ^ alpha ^ beta)
    except (Invalid, StopIteration):
        return False


def oracle(word, table):
    if len(word) != N:
        return False
    # Look at the physical locations of ones independently of the readers.
    def selected(block):
        if block.count(1) != 2:
            raise Invalid
        i = block.index(1)
        if i % 2 or not block[i+1]:
            raise Invalid
        return divmod(i//2, 2)
    try:
        z, beta = selected(word[:4*c])
        x, alpha = selected(word[4*c:-m])
    except Invalid:
        return False
    return sum(word[-m:]) % 2 == table[z][x] ^ alpha ^ beta


def good(table, z, row):
    col = 2*z + rng.randrange(2)
    word = bytearray(N)
    for i in (2*col, 4*c+2*row):
        word[i:i+2] = b"\x01\x01"
    word[-m:] = rng.getrandbits(8*m).to_bytes(m, "little").translate(PARITY)
    word[-1] ^= (sum(word) ^ row ^ col ^ table[z][row//2]) & 1
    return word


PARITY = bytes(i % 2 for i in range(256))


def exercise(name, table, read):
    checks = yes = 0

    def check(word, expected):
        nonlocal checks, yes
        assert oracle(word, table) == expected
        assert read(iter(word)) == expected
        checks += 1
        yes += int(expected)

    # Hit every signed row, every active strip and every fixed column.
    for row in range(2*m):
        word = good(table, row % r, row)
        check(word, True)
        word[-1] ^= 1
        check(word, False)
    for z in range(c):
        for row in (3, 2*m-2):
            check(good(table, z, row), True)
    word = good(table, r-1, 2*m-1)
    for i in range(N):
        check(word[:i], False)
    for extension in (b"\x01", bytes(2*N)):
        check(word+extension, False)
    for z in (0, r-1, r, c-1):
        word = good(table, z, 109)
        for i in range(0, 4*c+4*m, 23):
            word[i] ^= 1
            check(word, False)
            word[i] ^= 1
        bad = word.copy()
        bad[:4*c] = bytes(4*c)
        check(bad, False)
        bad = word.copy()
        bad[4*c:-m] = bytes(4*m)
        check(bad, False)
        other = 4*((z+1) % c)
        word[other:other+2] = b"\x01\x01"
        check(word, False)
    print(name, "positive, negative, all", yes, checks-yes, checks)


def test():
    left = columns([0]*(m//h))
    right = columns([rng.randrange(1 << r) for _ in range(m//h)])
    counts = profile(left)
    assert left != right and counts == profile(right)
    print("matched sets through two, base and doubled", len(counts))
    low = [col[:h] for col in left[:r]]
    tape = [(right[z], 4*(c-1-z)) for z in range(r)]
    exercise("repeated", left, lambda bits: repeated(bits, low))
    exercise("strips", right, lambda bits: strips(bits, tape))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    test()
