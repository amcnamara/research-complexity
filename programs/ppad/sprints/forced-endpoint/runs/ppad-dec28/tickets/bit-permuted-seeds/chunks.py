"""Binary row grouping and a physical comparison test with a high-use name."""
from collections import Counter, defaultdict
from itertools import product
from functools import reduce
from operator import xor, or_


def bits(n):
    while n:
        low = n & -n
        yield low
        n ^= low


def apply(matrix, word):
    return sum(((r & word).bit_count() % 2) << i for i, r in enumerate(matrix))


def inverse(a):
    n = len(a)
    m = [row | (1 << (n+i)) for i, row in enumerate(a)]
    for i in range(n):
        pivot = next((j for j in range(i, n) if (m[j] >> i) & 1), None)
        if pivot is None:
            return None
        m[i], m[pivot] = m[pivot], m[i]
        for j in range(n):
            if j != i and (m[j] >> i) & 1:
                m[j] ^= m[i]
    return [x >> n for x in m]


def controls(a):
    # Input positions attached directly to ground by a singleton row.
    mask = reduce(or_, (x for x in a if x.bit_count() == 1), 0)
    private = 0
    for x in a:
        assert x.bit_count() in (1, 2) and (x & mask).bit_count() == 1
        assert not (x & private)
        private |= x & ~mask
    return mask


def tiny(n):
    pool = [x for x in range(1, 1 << n) if x.bit_count() <= 2]
    eligible = involutions = 0
    for a in product(pool, repeat=n):
        b = inverse(a)
        if b is None or any(x.bit_count() > 2 for x in b):
            continue
        controls(a)
        eligible += 1
        involutions += int(list(a) == b)
    print('dimension', n, 'two-way matrices', eligible, 'involutions', involutions)


def axes(m):
    # Raw slots in reading order, starting at the most significant X bit.
    h = m+6
    return [(0 if j == m-1 else h-5-j, 2*h-5-j) for j in range(m)]


def comparisons(m, rows):
    pairs = axes(m)
    assert len({a for p in pairs for a in p}) == 2*m
    return [rows[x] ^ rows[y] for x, y in pairs]


def factor(groups, heavy, size):
    # Row additions take place before splitting a group into chunks.
    global_rows, chunks = [], []
    for bins, rows in groups:
        base, rest = {}, []
        for row in rows:
            while row & heavy:
                bit = (row & heavy) & -(row & heavy)
                if bit not in base:
                    base[bit] = row
                    global_rows.append(row)
                    break
                row ^= base[bit]
            else:
                assert row
                rest.append(row)
        for i in range(0, len(rest), size):
            chunks.append((bins, rest[i:i+size]))
    return global_rows, chunks


def prepare(m, a):
    u = 1
    while u**3 < m:
        u *= 2
    v = comparisons(m, a)
    mask = controls(a)
    use = Counter(b for row in v for b in bits(row & mask))
    heavy = sum(b for b, k in use.items() if k > u*u)
    assert heavy.bit_count() <= 2*u
    loads = [0]*(2*u)
    colour = {}
    for b in sorted(use):
        if heavy & b:
            continue
        c = min(range(len(loads)), key=loads.__getitem__)
        loads[c] += use[b]
        colour[b] = c
    assert max(loads) <= 2*u**2
    cells = defaultdict(list)
    for row in v:
        key = frozenset(colour[b] for b in bits(row & mask & ~heavy))
        assert len(key) <= 2
        if len(key) == 2:
            assert not row & heavy
        cells[key].append(row)
    empty = cells.pop(frozenset(), [])
    groups = list(cells.items())
    for i in range(0, len(empty), u*u):
        groups.append((frozenset({2*u+i//(u*u)}), empty[i:i+u*u]))
    pivots, chunks = factor(groups, heavy, u)
    assert len(pivots) <= 6*u*u and len(chunks) <= 5*u*u
    assert len(pivots)+sum(len(rs) for bins, rs in chunks) == m
    touch = Counter(c for bins, rs in chunks for c in bins)
    assert max(touch.values(), default=0) <= 4*u
    users = defaultdict(list)
    for bins, rows in chunks:
        names = reduce(or_, rows)
        assert not names & heavy
        for b in bits(names):
            assert all(bins & other for other in users[b])
            users[b].append(bins)
    return u, pivots, chunks


def example(m, fan):
    # A control shared by all X comparisons, and one per group on Y.
    a = [1 << i for i in range(2*(m+6)+15)]
    for i, (x, y) in enumerate(axes(m)):
        if x:
            a[x] ^= 1
        if i % fan == 0:
            root = y
        else:
            a[y] ^= 1 << root
    assert a[0] == 1
    for i, row in enumerate(a):
        assert reduce(xor, (a[b.bit_length()-1] for b in bits(row))) == 1 << i
    return a


def replay():
    for m in (8, 64, 512):
        fan = 3
        for a in (example(m, fan), example(m, m), [1 << i for i in range(2*(m+6)+15)]):
            u, pivots, chunks = prepare(m, a)
            raw = comparisons(m, a)
            rest = [r for _, rs in chunks for r in rs]
            for v in [0, *raw, (1 << len(a))-1]:
                assert bool(apply(raw, v)) == bool(apply(pivots+rest, v))
            print('m, cube scale, pivots, chunks', m, u, len(pivots), len(chunks))


if __name__ == '__main__':
    tiny(4)
    replay()
