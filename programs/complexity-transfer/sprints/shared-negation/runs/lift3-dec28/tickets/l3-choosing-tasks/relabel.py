"""Local checks for translation, repeated permissions and a pinned unused leaf."""
from collections import Counter
from itertools import product

stats = Counter()


def aggregate(bits, copies):
    masks = [i for i in range(4*copies) if bits >> (i//copies) & 1]
    responses = set()
    for vals in product(range(2), repeat=len(masks)):
        row = [0]*4
        for j,x in zip(masks, vals):
            row[j//copies] ^= x
        if sum(row) % 2:
            responses.add((row[0]^row[1], row[2]^row[3],
                           row[0]^row[2], row[1]^row[3]))
        stats['coefficient vectors'] += 1
    return responses


for b in range(16):
    assert aggregate(b, 1) == aggregate(b, 2)
    if b:
        assert 2*b.bit_count() >= 2
    stats['permission sets'] += 1
for vertex in range(16):
    for other,shift in product(range(16), repeat=2):
        assert (vertex^shift)^(other^shift) == vertex^other
        stats['translated differences'] += 1
    if vertex & 1 == (vertex >> 1) & 1:
        assert (vertex^1) & 3 != 3
for choices in product(range(2), repeat=4):
    extended = [z for z in product(range(2), repeat=5)
                if not z[-1] and all(a <= c for a,c in zip(z,choices))]
    original = [z for z in product(range(2), repeat=4)
                if all(a <= c for a,c in zip(z,choices))]
    assert [z[:-1] for z in extended] == original
    stats['inert choices'] += 1
print(dict(stats))
