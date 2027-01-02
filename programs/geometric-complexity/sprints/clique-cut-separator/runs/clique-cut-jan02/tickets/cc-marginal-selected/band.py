"""Exhaustive small carry boxes and periodic baseline tests."""
from fractions import Fraction as F
from itertools import combinations, product


def boxes():
    total = 0
    for width in range(1, 6):
        for n in range(1, 1 << width, 2):
            r = [F(n % (1 << i), 1 << i) for i in range(width+1)]
            a = min(min(v, 1-v) for v in r[1:])/8
            for signs in product((-a, a), repeat=2*width-1):
                moves = (0,)+signs[:width]
                sums = (0,)+signs[width:]
                prob = [v+d for v, d in zip(r, moves)]
                assert 0 < prob[-1] < 1
                for i, x in enumerate(prob[:-1]):
                    y, bit = prob[i+1], n >> i & 1
                    # Probabilities of carry pairs 00,01,10,11.
                    table = (1-y, y-x, 0, x) if bit else (1-x, 0, x-y, y)
                    assert min(table) >= 0 and sum(table) == 1
                    assert table[1]+table[3] == y and table[2]+table[3] == x
                    free = x if bit else 1-x
                    assert abs(sums[i]) <= free
                    pos = neg = 0
                    for idx, mass in enumerate(table):
                        if not mass:
                            continue
                        d = bit+(idx//2)-2*(idx % 2)
                        assert abs(d) <= 1
                        if not d:
                            assert free
                            pos += mass*(free+sums[i])/(2*free)
                            neg += mass*(free+sums[i])/(2*free)
                        else:
                            pos += mass*(d == 1)
                            neg += mass*(d == -1)
                    assert pos+neg == 1+sums[i]
                    assert pos-neg == moves[i]-2*moves[i+1]
                total += 1
    return total


def patterns():
    # At m=4 all patterns use at most four groups. Index 0 is a marker,
    # 1 and 2 are opposite literals, and 3 and 4 are fillers in each group.
    rows = []
    for x in range(32):
        lo = (x & 1) + ((x & 6) == 6)
        hi = (x & 1) + bool(x & 6)
        rows.append((lo, hi))
    good = [sum(x << (5*j) for j, x in enumerate(xs))
            for xs in product(range(32), repeat=4)
            if sum(rows[x][0] for x in xs) >= 1 and sum(rows[x][1] for x in xs) <= 2]
    columns = [int("".join(str(x >> i & 1) for x in good), 2) for i in range(20)]
    allbits = (1 << len(good))-1
    sizes = set()
    for x, y in combinations(columns, 2):
        for f, g in product((x, allbits ^ x), (y, allbits ^ y)):
            sizes.add((f & g).bit_count())
    assert min(sizes) > 0
    return len(good), sizes


def sparse(d, spacing):
    seen = {}
    for a in product((0, 1), repeat=d.bit_length()+1):
        z = sum(v << (j*spacing) for j, v in enumerate(a))
        if z % d in seen:
            w = abs(z-seen[z % d])
            assert w and w % d == 0
            return w
        seen[z % d] = z
    raise AssertionError


def periodic(sizes):
    g = 23
    h = 10*(g+10)
    count = 0
    for d in (9, 28, 53, 257, 953):
        w = sparse(d, h)
        band = w.bit_length()+4*h
        for z in sorted(sizes):
            # Include a high part with the same nonzero residue.
            v = z + (1 << 113)*((1 << g)-1)
            center = v*((1 << (g*(band//g+2)))-1)//((1 << g)-1)
            for k in (-128, -1, 1, 128):
                word = center + ((k*w) << (2*h))
                bits = bin(word)[2:][::-1][h:band]
                assert "1"*(3*g+12) not in bits and "0"*(3*g+12) not in bits
                count += 1
    return count


if __name__ == "__main__":
    print("carry corners", boxes())
    number, sizes = patterns()
    print("tight patterns", number, "cell counts", sorted(sizes))
    print("periodic tests", periodic(sizes))
