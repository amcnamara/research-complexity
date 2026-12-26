"""A positive 16-bit block with two differently ordered sums and one carry each."""
from itertools import product

R = 8
M = 4
LOW = M-1
DEN = 2**28
ALL = (1 << LOW)-1


def walsh(a, b):
    return (-1)**((a & b).bit_count())


def move(y):
    return (y & 8) + ((y & 1) << 2) + ((y & 6) >> 1)


def coordinates(x, y, z, w):
    return (x+y-z, x+move(y)-w)


def h(label, edge, power):
    return walsh(label, 2*edge+power)


def table(parent, left, right):
    total = DEN**2
    for e in range(2):
        l, r = h(left, e, 1), h(right, e, 1)
        squared = h(left, e, 2)+h(right, e, 2)+2*l*r
        if parent is None:
            total -= squared
        else:
            total += DEN*h(parent, e, 1)*(l+r)+h(parent, e, 2)*squared
    return total


def leaf(parent, values):
    # beta = 1/DEN, each signed reading has denominator 2^M
    d = DEN*(1 << M)
    return d*d + sum(d*h(parent, e, 1)*v+h(parent, e, 2)*v*v
                     for e, v in enumerate(values))


def compile_table(root):
    labels = [None] if root else range(R)
    table_rows = [[table(i, j, k) for j, k in product(range(R), repeat=2)]
                  for i in labels]
    values = sum(table_rows, [])
    assert min(values) > 0
    assert 2**24*(max(values)-min(values)) <= min(values)
    return table_rows


def contract(word, joins, root):
    raw = word[0]+(word[1] << M)+(word[2] << (2*M))+(word[3] << (3*M))
    messages = []
    for j in range(4*M):
        val = raw & (1 << j)
        vals = coordinates(*[(val >> (i*M)) % (1 << M) for i in range(4)])
        message = [leaf(i, vals) for i in range(R)]
        assert min(message) > 0
        messages.append(message)
    # Keep a single implicit denominator per level. The mean is exactly one
    # until the final contraction. Child edge laws are uniform.
    while len(messages) > 1:
        merged = []
        rows = root if len(messages) == 2 else joins
        for left, right in zip(messages[::2], messages[1::2]):
            products = [a*b for a in left for b in right]
            merged.append([sum(a*b for a, b in zip(row, products)) for row in rows])
        messages = merged
    return messages[0][0]


def main():
    joins, root = compile_table(False), compile_table(True)
    base = contract((0, 0, 0, 0), joins, root)
    denom = (DEN**5 * (1 << M))**2
    count = 0
    for x, y in product(range(1 << LOW), repeat=2):
        for delta in (0, 1, 8):
            word = (x, y, (x+y) ^ delta, x+move(y))
            diff = sum(d*d for d in coordinates(*word))
            assert contract(word, joins, root)*denom == base*(denom-diff)
            count += 1
    print("exact contractions", count)

    cuts = []
    for a, b in product(range(1 << LOW), repeat=2):
        if 2 <= a.bit_count()+b.bit_count() <= 4:
            # One path through a sum bit for every opposed data pair.
            cuts.append((a ^ b).bit_count()+(a ^ move(b)).bit_count())
    assert min(cuts) == 2
    print("balanced data cuts", len(cuts), "minimum split paths", min(cuts))

    total = 0
    for bits in range(1, 9):
        size = 1 << bits
        for c, mask in product(range(size), repeat=2):
            mixed = {(x & mask) | ((x+c) & (size-1-mask)) for x in range(size)}
            assert len(mixed) == size
            total += 1
    print("distinct carry and mask cases", total)


if __name__ == "__main__":
    main()
