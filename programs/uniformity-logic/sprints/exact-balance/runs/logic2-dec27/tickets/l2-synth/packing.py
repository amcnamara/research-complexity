"""Small example of the two encodings. This is not the asymptotic coloring."""
from fractions import Fraction
from itertools import product


def bits(value, width):
    assert 0 <= value < 1 << width
    return format(value, f"0{width}b")


def pack(n, mode, fields):
    """Three disjoint numeric contributions. Observer supplies the header."""
    header = '1' + str(mode) + '1' * n + '0'
    columns = [(1, header)] + fields
    total = sum(len(word) for _, word in columns)
    terms = [0, 0, 0]
    for party, word in columns:
        total -= len(word)
        terms[party] += int(word, 2) << total
    assert bin(sum(terms))[2:] == ''.join(w for _, w in columns)
    return terms


def parse(z, width):
    """In the large family the entry width is 10N. This fixture uses one bit."""
    raw = bin(z)[2:]
    mode = int(raw[1])
    n = raw.index('0', 2) - 2
    at = n + 3

    def take(count):
        nonlocal at
        at += count
        return int(raw[at-count:at], 2)

    query, table = take(n), take(n)
    if mode:
        k, labels = n*n, 2**n
        slot, group, color = take(k), take(n), take(1)
        size = k * labels * labels * width
        difference = take(size) ^ take(size)
        omitted = sum(1 << (v * labels + g) for v in range(k)
                      for g in range(labels) if slot >> v & 1 and g != group)
        accept = bool(color)
        for row in range(labels):
            for j in range(width):
                start = (row * width + j) * k * labels
                mask = (difference >> start) & ((1 << (k * labels)) - 1)
                accept &= mask in (0, omitted)
    else:
        probes, menu = take(9), take(512)
        accept = (menu >> probes) & 1
    assert at == len(raw)
    return int(accept and table & query != 0)


def fixture():
    n, labels, k = 2, 4, 4
    size = labels * k * labels
    # Selection {0}, color the parity of the first two diagonal slots.
    array = sum((j & 1) << (j*k*labels + j) for j in range(labels))
    exact_cases = 0
    for group, u, i, table in product((1, 3), range(k), (0,), range(4)):
        removed = sum(1 << (u * labels + j) for j in range(labels) if j != group)
        for row in range(labels):
            for delta in (0, removed, 1 << (((u+1) % k)*labels + group),
                          1 << (u*labels + (group+1) % labels)):
                representative = array ^ (delta << (row*k*labels))
                color = sum(representative >> (group*k*labels + v*labels + group) & 1
                            for v in range(2)) % 2
                terms = pack(n, 1, [(2, bits(1 << i, n)), (1, bits(table, n)),
                                    (1, bits(1 << u, k)), (1, bits(group, n)),
                                    (1, str(color)), (0, bits(array, size)),
                                    (1, bits(representative, size))])
                expected = int(delta in (0, removed) and table & 1)
                assert parse(sum(terms), 1) == expected
                exact_cases += 1
    # On a fixed false restriction of rank one, count probe escapes.
    # Take a visible basis coordinate at slot 1 and label 1.
    omitted = 0b1101
    visible = 1 << (labels + 1)
    escapes = 0
    for z in range(1 << (labels*k)):
        in_plane = (z & omitted).bit_count() % 2 == 0
        escapes += 8 if in_plane and z & visible else 16
    rate = Fraction(escapes, 1 << (labels*k+labels))
    assert rate == Fraction(7, 8) and rate**9 < Fraction(1, 3)
    # Observer fixes the table even before seeing the actual nine bits.
    packed = 0
    for mask, expected in ((0, 0), (511, 357), (89, 481)):
        menu = sum(1 << m for m in range(512) if (m ^ expected) & mask == 0)
        for m, i in product(range(512), range(n)):
            pieces = pack(n, 0, [(2, bits(1 << i, n)), (1, bits(1, n)),
                                 (0, bits(m, 9)), (1, bits(menu, 512))])
            assert parse(sum(pieces), 1) == (i == 0 and (m ^ expected) & mask == 0)
            packed += 1
    print("restriction examples", exact_cases, "menu examples", packed,
          "rank-one escape", rate**9)


if __name__ == "__main__":
    fixture()
