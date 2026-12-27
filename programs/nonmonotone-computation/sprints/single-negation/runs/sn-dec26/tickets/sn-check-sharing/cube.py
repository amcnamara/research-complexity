"""Reduced full-cube test for positive parity recovery and the clip wrapper."""

from functools import cache
from itertools import combinations, product

# Four cells are the vertices of a tetrahedron. Each reads the values
# at its three incident edges. Any two cell lists cover five positions.
CELLS = range(4)
LISTS = ((0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5))
ROWS = ((0, 1, 4), (1, 2, 3, 4, 5))
SEEDS = ((0, 0, 0, 1), (0, 1, 1, 1), (0, 1, 0, 1), (0, 0, 1, 1))


def prefix(mask, width):
    # Build the prefix OR tree bottom up. For each level obtain both
    # truth wires of the last bit of every prefix.
    current = [mask >> i & 1 for i in range(1 << width)]
    rails = []
    while len(current) > 1:
        rails.append(int(any(current[::2])) + 2*int(any(current[1::2])))
        current = [a | b for a, b in zip(current[::2], current[1::2])]
    return rails


def repeated():
    # Compare all cell truth tables, allowing two occurrences of position 2.
    positions = (2, 0, 2, 1)
    for mask in range(1 << 16):
        direct = [0]*3
        for letter in range(16):
            if mask >> letter & 1:
                for j, i in enumerate(positions):
                    direct[i] |= 1 << (letter >> j & 1)
        tree = [0]*3
        for sign, i in zip(prefix(mask, 4), positions):
            tree[i] |= sign
        assert direct == tree
    print("letter subsets incl. contradictory repeats", 1 << 16)


def xor(a, b):
    # Low wire for possible zero, high wire for possible one.
    return ((a & b) & 1 | ((a & b) >> 1)) | (((a >> 1 & b) | (b >> 1 & a)) & 1) << 1


def round_once(s):
    result = list(s)
    for row in ROWS:
        pref, suff = [1], 1
        for i in row:
            pref.append(xor(pref[-1], s[i]))
        for j in reversed(range(len(row))):
            i = row[j]
            result[i] |= xor(pref[j], suff)
            suff = xor(s[i], suff)
    return tuple(result)


def verify_parity():
    # A direct set interpretation for arbitrary arities, including gaps.
    choices = [(), (0,), (1,), (0, 1)]
    for s in product(range(4), repeat=6):
        want = list(s)
        for row in ROWS:
            for i in row:
                for v in product(*(choices[s[j]] for j in row if i != j)):
                    want[i] |= 1 << (sum(v) % 2)
        assert round_once(s) == tuple(want)
    print("arbitrary sign states", 4**6)


def encode(x):
    y = [x >> i & 1 for i in range(4)]
    y += [y[0] ^ y[1]]
    y += [y[1] ^ y[2] ^ y[3] ^ y[4]]
    return tuple(1 + sum(y[j] << h for h, j in enumerate(row)) for row in LISTS)


def project(x, msg):
    return tuple(cell if (x >> (i//2) & 1) else 0 for i, cell in enumerate(encode(msg)))


def recover(raw):
    s = [0]*6
    for cell, group in zip(raw, LISTS):
        if cell:
            for h, i in enumerate(group):
                s[i] |= 1 << ((cell-1) >> h & 1)
    s = tuple(s)
    for _ in range(6):
        s = round_once(s)
    return s


@cache
def summary(raw):
    # A cell digit is 0 for empty, 1..8 for a singleton, 9..15 for
    # weight 2..8. Collisions already trigger the early override.
    lower = sum(1 << i for i in range(2) if raw[2*i] and raw[2*i+1])
    upper = sum(1 << i for i in range(2) if raw[2*i] or raw[2*i+1])
    collision = max(raw) > 8
    count = sum(a-7 if a > 8 else int(a != 0) for a in raw)
    if collision or count < 2:
        return lower, upper, collision, count, 0, 0
    rails = recover(raw)
    assert all(rails)
    zero = sum(1 << i for i in CELLS if rails[i] & 1)
    one = sum(1 << i for i in CELLS if rails[i] & 2)
    return lower, upper, collision, count, zero, one


def classes():
    # Enumerate all cell digits and every image of a single-bit increase.
    larger = [range(1, 9)] + [(9,)]*8 + [(i+1,) for i in range(9, 15)] + [()]
    ids, arcs = {}, set()

    def index(raw):
        return ids.setdefault(summary(raw), len(ids))

    for raw in product(range(16), repeat=4):
        i = index(raw)
        for j, a in enumerate(raw):
            for b in larger[a]:
                arcs.add((i, index(raw[:j]+(b,)+raw[j+1:])))
    return ids, arcs


def eval_bit(x, y, f, p):
    a, d, dup, r, u, v = x
    b, e, more, s, w, t = y
    high = r+s >= 2*p
    low = high or f[a] or f[b] or a.bit_count() >= p or b.bit_count() >= p
    take = dup or more or (f[d] and d.bit_count() >= p) or (f[e] and e.bit_count() >= p)
    if high and not take and min(r, s) >= 2:
        zero = (u & w) | (v & t)
        one = (u & t) | (v & w)
        assert zero | one == 15
        # Evaluate the given source U OR (L AND NOT H) with both
        # signs. At contradictory inputs H and its dual may both fire.
        for D in (d, e):
            positive, negative = one & 3, zero & 3
            H = positive.bit_count() >= p
            Hbar = negative.bit_count() >= 3-p
            U = f[positive] and H
            L = f[positive] or H
            if U or (L and Hbar) or D & negative:
                take = True
            zero >>= 2
            one >>= 2
    upper = high and take
    g = f[a] or f[b] or upper
    assert low == (g or high) and upper == (g and high)
    assert g == (upper or (low and not high))
    return g + 2*low + 4*upper


def run():
    for i, j in combinations(CELLS, 2):
        assert len(set(LISTS[i]+LISTS[j])) == 5
    for msg, bits in product(range(16), range(16)):
        z = tuple(a if bits >> i & 1 else 0 for i, a in enumerate(encode(msg)))
        for j, value in enumerate(recover(z)[:4]):
            true = 1 << (msg >> j & 1)
            assert value == true or (bits.bit_count() < 2 and value == 0)
    ids, arcs = classes()
    print("block states, directed cover images", len(ids), len(arcs))
    checks = joins = 0
    for f, p in product(SEEDS, (1, 2)):
        table = [bytes(eval_bit(x, y, f, p) for y in ids) for x in ids]
        for axis in (table, map(bytes, zip(*table))):
            packed = [int.from_bytes(row, 'little') for row in axis]
            assert all(packed[i] & ~packed[j] == 0 for i, j in arcs)
        for x, z in product(CELLS, range(16)):
            i = ids[summary(project(x, z))]
            assert table[i][0] & 1 == table[0][i] & 1 == f[x]
            for y in CELLS:
                if not f[x] and not f[y]:
                    j = ids[summary(project(y, z ^ (x + 4*y)))]
                    assert table[i][j] & 1 == 0
                    joins += 1
        checks += len(ids)**2
    print("output triples, compatible joins", checks, joins)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions")
    repeated()
    verify_parity()
    run()
