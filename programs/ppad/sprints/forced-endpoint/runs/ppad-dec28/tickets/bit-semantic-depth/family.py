"""Finite controls for the synthetic chain. Bit i is position i in its block."""
from itertools import combinations, permutations, product


def bit(x, i):
    return (x >> i) & 1


def parameters(n):
    for s in range(n//2+1):
        for births in combinations(range(3, n+3), s):
            for unused in product(*(range(1, u) for u in births)):
                for rows in permutations(range(1, n+1), 2*s):
                    yield tuple(zip(rows[:s], rows[s:], unused, births))


def clock_map(c, z, L, forward):
    # Clock bit zero is the implicit sentinel. Store only the variable bits.
    if forward:
        shifted = (c << 1 | 2) & ((1 << (L+1))-1)
        return shifted, c & ~shifted & ~z
    return c >> 1 & ~1, z


def data_map(c, x, y, chain, n, forward):
    # The fixed zero bits in x and y are outside the stored blocks as well.
    c |= 1
    if forward:
        y1 = ((x ^ (y << 1)) & (c >> (n+1))) & ((1 << (n+1))-2)
        x1 = 0
        values = x | bit(c, 2)
        prev = 0
        for i, a, d, u in chain:
            x1 |= ((bit(values, prev) ^ bit(values, a)) & bit(c, u-1)) << i
            prev = i
    else:
        y1 = y & (c >> (n+3))
        x1 = x
        for i, a, d, u in chain:
            if bit(c, d+1) != bit(c, u+1):
                x1 &= ~(1 << i)
    return x1, y1


def at_time(t, n, chain):
    x = sum(1 << i for i, _, _, u in chain if t >= u)
    y = 0
    for i in range(1, n+1):
        if t >= n+2+i:
            y |= ((x % (2 << i)).bit_count() % 2) << i
    return x, y


def prefix(t):
    return (2 << t)-2


def graph_checks():
    n = 4
    L = 2*n+2
    # Clock and check outputs are independent of all x, y and hidden parameters.
    viable = []
    for c, z in product(range(0, 2 << L, 2), repeat=2):
        cp, zp = clock_map(c, z, L, True)
        if clock_map(cp, zp, L, False) == (c, z):
            viable.append((c, z, cp, zp))
    assert viable == [(prefix(t), 0, prefix(t+1), 0) for t in range(L)]
    assert clock_map(0, 0, L, False) == (0, 0)
    count = [0]*(n//2+1)
    for chain in parameters(n):
        count[len(chain)] += 1
        assert data_map(0, 0, 0, chain, n, False) == (0, 0)
        for t, (c, _, cp, _) in enumerate(viable):
            expected = at_time(t, n, chain)
            found = []
            for x, y in product(range(0, 2 << n, 2), repeat=2):
                xp, yp = data_map(c, x, y, chain, n, True)
                if data_map(cp, xp, yp, chain, n, False) == (x, y):
                    found.append(((x, y), (xp, yp)))
            assert found == [(expected, at_time(t+1, n, chain))]
        assert bit(at_time(L, n, chain)[1], n) == len(chain) % 2
    print("n=4 chains by length", count, "clock/check inputs", 1 << (2*L),
          "remaining data inputs over all chains", sum(count)*len(viable)*(1 << (2*n)))


def collisions():
    # A fixed-list switch at n=5. Exhaust every inconsistent mask on clocks
    # and data for the last row. Parity and check inputs cannot affect it.
    n = 5
    old = ((1, 3, 1, 3),)
    new = old + ((2, 4, 4, 6),)
    kept, exposed = [0, 0], [0, 0]
    for c, x, forward in product(range(0, 2 << (2*n+2), 2), range(0, 2 << n, 2), (False, True)):
        left = data_map(c, x, 0, old, n, forward)
        right = data_map(c, x, 0, new, n, forward)
        assert left[1] == right[1] and left[0] ^ right[0] in (0, 1 << 2)
        agree = bit(x, 1) == bit(x, 4) if forward else bit(c, 5) == bit(c, 7)
        if agree:
            assert left == right
            kept[forward] += 1
        if left != right:
            exposed[forward] += 1
    assert min(exposed) > 0
    print("matching masks P,S", kept, "distinguishing masks P,S", exposed)


if __name__ == "__main__":
    graph_checks()
    collisions()
