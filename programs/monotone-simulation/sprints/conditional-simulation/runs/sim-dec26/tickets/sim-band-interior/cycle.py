"""Check arbitrary subunions and off-interval wires in the cycle construction."""
from itertools import product
from math import comb


def address(d, i, j, z, y):
    if i+z < d:
        return i
    if i+z == d:
        return d+j+1-y
    return 2*d+1+i


def runs(keys):
    labels = [y for r, y in sorted(set(keys))]
    return 1+sum(a > b for a, b in zip(labels, labels[1:]))


def subunions():
    total = 0
    for d in range(1, 5):
        layers = [(i, j, [(address(d, i, j, z, y), y)
                          for z, y in product(range(d+2), range(2))])
                  for i, j in product(range(d), repeat=2)]
        for mask in range(1, 1 << (d*d)):
            rows = []
            blocks, offsets = set(), set()
            for pos, (i, j, keys) in enumerate(layers):
                if mask >> pos & 1:
                    blocks.add(i)
                    offsets.add(j)
                    rows.extend(keys)
            k = runs(rows)
            assert k == 2*len(blocks)+len(offsets)-1
            assert k*k >= 4*mask.bit_count()
            total += 1
    return total


def readout():
    checks = 0
    for d in range(1, 8):
        for a, b, z, f, default, t in product(range(d), range(d), range(d+2),
                                                range(2), range(2), range(6*d+2)):
            expected = 2*address(d, a, b, z, f)+f >= t
            # Both extreme settings of every off-interval wire suffice
            # since the formula is increasing in the supplied wires.
            terms = []
            for i in range(a+1):
                block = f if i == a else default
                lower = 2*i+block >= t
                upper = 2*(2*d+1+i)+block >= t
                mid = any(2*(d+j+1)-1+(1-f if (i, j) == (a, b) else default) >= t
                          for j in range(d) if (i, j) <= (a, b))
                terms.append(lower or (i+z >= d and mid) or (i+z > d and upper))
            assert expected == any(terms)
            checks += 1
    return checks


def incident():
    # Check the common weight lies in both intervals.
    checks = 0
    for v in range(18, 240):
        b = (v+1)//2
        for d in range(1, b-4):
            w = comb(b, 2)+d+2
            for z in range(d+2):
                p = b+1+z
                assert p <= min(v, 2*(b-1))
                assert 1+z <= d+2 <= b
                assert p-1 <= w <= comb(p, 2)-(p-b+1)
                checks += 1
    return checks


if __name__ == "__main__":
    print("subunions", subunions())
    print("score tests", readout())
    print("common weights", incident())
