"""Clipped flag and two test laws on independent endpoint comparisons."""
from itertools import product


def flag(x, m):
    lefts = [(x >> (4*i)) & 3 for i in range(m)]
    w = sum(a.bit_count() for a in lefts)
    if w != m:
        return int(w > m)
    # At exact weight, the positives below are the physical substitutes
    # for the complemented nonswitch (left) inputs.
    for i, a in enumerate(lefts):
        for offset in range(2):
            l = (a >> offset) & 1
            assert int(w - l >= m) == 1 - l
    if any(a not in (1, 2) for a in lefts):
        return 0
    return int(all(a & (x >> (4*i + 2)) for i, a in enumerate(lefts)))


def install(m, y, s, z):
    val = 0
    for i in range(m):
        val |= 1 << (4*i + (((y ^ z) >> i) & 1))
        val |= 1 << (4*i + 2 + ((z >> i) & 1))
        if (s >> i) & 1:
            val |= 12 << (4*i)
    return val


def main():
    edges = cases = pairs = 0
    for m in range(1, 5):
        tab = [flag(x, m) for x in range(1 << (4*m))]
        for x, f in enumerate(tab):
            for i in range(4*m):
                if not (x >> i) & 1:
                    assert f <= tab[x | (1 << i)]
                    edges += 1
        for y, s, z in product(range(1 << m), repeat=3):
            x = install(m, y, s, z)
            assert tab[x] == int(y & ~s == 0)
            cases += 1
        for s, z in product(range(1 << m), repeat=2):
            for i in range(m):
                if s >> i & 1:
                    for y in (s, 0):
                        x = install(m, y, s, z)
                        x0 = install(m, y, s ^ (1 << i), z)
                        assert (x ^ x0).bit_count() == 1
                        assert tab[x] == 1
                        assert tab[x0] == int(y == 0)
                    pairs += 1
    print("edges", edges, "settings", cases, "paired laws", pairs)


if __name__ == "__main__":
    main()
