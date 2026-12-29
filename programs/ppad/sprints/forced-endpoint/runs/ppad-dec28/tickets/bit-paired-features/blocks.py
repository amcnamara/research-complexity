"""Binary matrix checks for the obligatory cut examples, with no external imports."""
from collections import Counter, defaultdict
from itertools import product

from check import rank


def parity(x):
    return x.bit_count() & 1


def dot(x, y):
    return parity(x & y)


def label(x, first=0):
    s = 0
    while x:
        i = (x & -x).bit_length()-1
        s ^= i + first
        x &= x-1
    return s


def disjoint_key(x):
    i = label(x)
    c = x ^ (1 << i)
    assert label(c) == 0
    return parity(x), c, c >> i & 1


def triangle(x):
    n = x.bit_count()
    return (n * (n + 1) // 2) % 2


def change(x):
    y = 0
    while x:
        i = (x & -x).bit_length()-1
        y ^= (1 << i) | ((1 << (i-i%2)) - 1)
        x &= x-1
    return y


def overlap_key(n, x):
    y = change(x)
    s = label(y, 1)
    e = (0 if s == 0 else (1 << n)-1 if s == n+1 else 1 << (s-1))
    c = y ^ e
    assert label(c, 1) == 0
    return c


def overlapping(n):
    """Build the 2n explicit pairs on 2n records. Bits 0..n-1 are row data."""
    terms = []
    for i in range(0, n, 2):
        linear = triangle(change(1 << i))
        assert linear == triangle(change(1 << (i+1)))
        for a, b in product((0, n), repeat=2):
            terms.append((a+i, b+i+1, linear if a == b else 0))
    assert len(terms) == 2*n
    assert set(Counter(p for a, b, _ in terms for p in [a, b]).values()) == {2}

    def query(x, y):
        w = x | (y << n)
        out = 0
        for i, j, linear in terms:
            a, b = w >> i & 1, w >> j & 1
            out ^= (a & b) ^ (linear & (a ^ b))
        return out

    words = range(1 << n)
    assert len(set(map(change, words))) == len(words)
    groups = defaultdict(list)
    for x in words:
        assert query(x, 0) == triangle(change(x))
        groups[overlap_key(n, x)].append(x)
    assert len(groups) * (n+2) == len(words)
    for group in groups.values():
        assert len(group) == n+2
        for x, y in product(group, repeat=2):
            assert query(x, y) == int(x != y)
    return query, lambda x: overlap_key(n, x)


def blocks(n, t, overlap):
    """Check every transcript at every input, including off-transcript fillings."""
    ask, key = overlapping(n) if overlap else (dot, disjoint_key)
    mask = (1 << n)-1
    words = range(1 << (n*t))
    codes = [[(x >> (i*n)) & mask for i in range(t)] for x in words]
    ids = [tuple(map(key, code)) for code in codes]
    answers = range(1 << t)
    entries = [[0]*len(words) for _ in answers]
    paths = [[0]*len(words) for _ in answers]
    for x, y in product(words, repeat=2):
        a = sum(ask(u, v) << i for i, (u, v) in enumerate(zip(codes[x], codes[y])))
        paths[a][x] |= 1 << y
        if ids[x] == ids[y]:
            b = 0 if overlap else sum(tag[0] << i for i, tag in enumerate(ids[x]))
            entries[b][x] |= 1 << y
        assert (entries[a][x] >> y) & 1 == (x == y)

    costs = []
    for b in answers:
        d, p = rank(entries[b]), rank(paths[b])
        for x in words:
            assert (entries[b][x] & paths[b][x]) == (paths[b][x] & (1 << x))
        if overlap:
            if b == 0:
                assert p == (n+2)**t and d*p == len(words)
            else:
                assert d == 0
        else:
            assert (n**t)*d <= len(words)
            assert d*p >= len(words) >> t
            assert p <= (n+1)**t
        costs.append((d, p))
    print("overlap" if overlap else "disjoint", n, t, "(leaf rank, indicator rank)", costs)


def rotate(n, t):
    """Selectors change the cut. Form matrices separately in each leaf's coordinates."""
    ask, key = overlapping(n)
    k = t*(n+1)
    words = range(1 << k)
    payload = (1 << n)-1
    answers = range(1 << t)
    codes = [[(x >> (i*(n+1))) & payload for i in range(t)] for x in words]
    selectors = [sum(((x >> (i*(n+1)+n)) & 1) << i for i in range(t)) for x in words]
    classes = [tuple(map(key, c)) for c in codes]

    def route(x, y):
        return selectors[x] ^ sum(ask(u, v) << i for i, (u, v)
                                  in enumerate(zip(codes[x], codes[y])))

    def orient(b, x, y):
        swap = sum(((b >> i) & 1) << (i*(n+1)) for i in range(t))
        return x ^ ((x ^ y) & swap), y ^ ((x ^ y) & swap)

    def entry(b, u, v):
        return selectors[u] == selectors[v] == b and classes[u] == classes[v]

    for x, y in product(words, repeat=2):
        b = route(x, y)
        assert entry(b, *orient(b, x, y)) == (x == y)

    for b in answers:
        test, leaf = [], []
        for u in words:
            test.append(sum(int(route(*orient(b, u, v)) == b) << v for v in words))
            leaf.append(sum(int(entry(b, u, v)) << v for v in words))
        assert rank(test) == (n+2)**t
        assert rank(leaf)*(n+2)**t == 1 << (n*t)
        assert all((test[u] & leaf[u]) == ((selectors[u] == b) << u) for u in words)
    print("changed cuts", n, t, "width", rank(leaf), "inputs", len(words)**2)


def single_product():
    """All maximal rectangles for x1*y2+x3+y4=0, with every fixed mask."""
    words = range(16)

    def on(x, y):
        return (x & 1) * (y >> 1 & 1) ^ (x >> 2 & 1) ^ (y >> 3 & 1) == 0

    # Expand to entire row types, then take every compatible column.
    assert all(on(x, y) == on(x & 5, y) for x, y in product(words, repeat=2))
    best = [0]*16
    for types in range(1, 16):
        rows = [x for x in words if types >> ((x & 1) + ((x & 4) >> 1)) & 1]
        cols = [y for y in words if all(on(x, y) for x in rows)]
        for z in words:
            size = len({x & z for x in rows} & {y & z for y in cols})
            best[z] = max(best[z], size)
    assert max(best) == best[15] == 2
    print("single product, 16 masks, largest reached identity", max(best))


def switch():
    """Two matchings selected by a printed mask. The tree order depends on it."""
    n = 4
    order = [tuple(range(n)), (1, 0, 3, 2)]
    count = 0
    for selector, x, y in product((0, 1), range(1 << n), range(1 << n)):
        v = sum((y >> j & 1) << i for i, j in enumerate(order[selector]))
        answer = dot(x, v)
        kx, kv = disjoint_key(x), disjoint_key(v)
        got = kx == kv and kx[0] == answer
        desired = all((x >> i & 1) == (y >> j & 1) for i, j in enumerate(order[selector]))
        assert got == desired
        count += 1
    print("switched matching inputs", count)


if __name__ == "__main__":
    for n, t in [(4, 1), (8, 1), (4, 2)]:
        blocks(n, t, False)
    for n, t in [(2, 1), (6, 1), (2, 2)]:
        blocks(n, t, True)
    overlapping(14)
    print("14 bits, checked all transformed words and all in-class pairs")
    for n, t in [(2, 1), (6, 1), (2, 2)]:
        rotate(n, t)
    single_product()
    switch()
