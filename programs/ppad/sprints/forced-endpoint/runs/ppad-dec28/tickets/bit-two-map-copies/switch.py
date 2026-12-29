"""No assumed agreement of the two observations at a location.
Check a single selected bit on each side, then the binary timing trees."""
from itertools import product

BITS = (0, 1)


def one_way(i, mode, b, fresh, dec_b, dec_old):
    # Time 0 -> 1 is the operation. All other steps transport operands.
    old = dict(same=fresh, load=0, refine=fresh & (1-b), xor=fresh ^ b)[mode]
    mask = int(mode in ('load', 'xor') or (mode == 'refine' and dec_b))
    claim = dec_old if mode == 'xor' else 0

    def true(t):
        return old if t <= 0 else fresh

    def special(t):
        return mask if t in (0, 1) else 0

    def tests(t, a, r, b_read):
        if (r[0] and a) or (r[1] and not a):
            return False
        if t in (0, 1) and mode in ('xor', 'refine') and b_read != dec_b:
            return False
        if t == 0 and special(t) and a != claim:
            return False
        if t == 1 and mode == 'xor' and a != claim ^ dec_b:
            return False
        return True

    def rails(t, x):
        return (0, 0) if special(t) else (1-x, x)

    legal = 0
    for u, v, w, z in product(BITS, repeat=4):
        # A on the left and right, B on the left and right.
        # F and G write the two fresh reads and the ordinary B rails.
        if v != true(i+1) or w != b:
            continue
        if w != z:  # ordinary rails written both ways and checked
            continue
        jt, jh = rails(i, v), rails(i+1, u)
        if u != (jh[1] | (special(i+1) & claim)):
            continue
        if not (tests(i, u, jt, w) and tests(i+1, v, jh, z)):
            continue
        assert (u, v, w, z) == (true(i), true(i+1), b, b)
        assert (jt, jh) == (rails(i, u), rails(i+1, v))
        legal += 1
    if dec_b == b and dec_old == old:
        assert legal == 1
    return legal


def windows(d):
    t = 2*d+5
    f = d+2
    ranges = [(-f-1, f-1), (-f+1, f+1)]
    # Each node is specified by an interval of ages, including the offset.
    # A level-0 age denotes an existing primary copy.
    nodes = set()

    def add(l, h):
        if (l, h) in nodes:
            return
        nodes.add((l, h))
        assert -(t-2) <= l <= h <= t-2
        if l != h:
            mid = (l+h)//2
            for shift in (-1, 1):
                add(l+shift, mid+shift)
                add(mid+1+shift, h+shift)
    for r in ranges:
        add(*r)
    # Any unit vector of the overlapping primary copies, across an adjacency.
    # OR preserves arbitrary unions of unit vectors. Check all-zero too.
    for p in range(-t, t+1):
        for l, h in nodes:
            if l == h:
                continue
            for shift in (-1, 1):
                mid = (l+h)//2
                a = l+shift <= p+shift <= mid+shift
                b = mid+1+shift <= p+shift <= h+shift
                assert (a or b) == (l <= p <= h)
        for (l, h), step in zip(ranges, (1, -1)):
            assert (l <= p <= h) == (-f <= p+step <= f)
    return t, len(nodes)


def print_budget(m):
    # Allocate four disjoint aligned tables of operands, padded at the end.
    # Use a smaller dummy as the first name, a variable second name.
    w = (m-1).bit_length()
    unit = 1 << w
    # One physical response per old map, row and argument in each new map.
    n = 5*unit + 8*m
    outw = (n-1).bit_length()
    for direction in range(2):
        counts = {}
        for side, row, col in product(range(2), range(m), range(2)):
            base = (1+2*direction+side) * unit
            record = [0]*outw + [((base >> j) & 1) if j >= w else
                      (side, row, col, j) for j in range(outw)] + [0, 0, 1, 1]
            for v in record:
                if isinstance(v, tuple):
                    counts[v] = counts.get(v, 0) + 1
            for j in {0, row, m-1}:
                name = sum((v if type(v) is int else (j >> v[-1]) & 1) << i
                           for i, v in enumerate(record[outw:2*outw]))
                assert name == base + j < n and name != 0
        assert len(counts) == 4*m*w and all(v == 1 for v in counts.values())


if __name__ == '__main__':
    N = passed = 0
    for args in product(range(-2, 3), ('same', 'load', 'refine', 'xor'), BITS,
                        BITS, BITS, BITS):
        passed += one_way(*args)
        N += 1
    print('assignments', N*16, 'survive', passed)
    print('timing trees', [windows(d) for d in (16, 32, 65, 128)])
    for m in range(2, 131):
        print_budget(m)
    print('name layouts', 129)
