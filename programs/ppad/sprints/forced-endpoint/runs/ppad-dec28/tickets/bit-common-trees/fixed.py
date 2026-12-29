"""Check fixed wiring, deliberate off-promise changes, and transcript squares."""
from itertools import product
from random import Random

from matching import P_TAG, S_TAG, ZERO, assert_slots, encode, rank, records, replay, words


def fixed(x, edges, mask, kind, *, broken=False, extra=False):
    """Use c and h slots after the data. The spare tag can add one red path."""
    r, b = len(x), len(edges)
    first = 2 + r
    s = list(S_TAG)
    p = list(P_TAG)
    if extra:
        s = [(0, 1, (0, 1, 0, 1)), (0, 1, (1, 0, 0, 1))]
        p = [(0, 1, (0, 0, 0, 1)), (0, 1, (0, 0, 1, 1))]
    s.extend((0, 1, (0, v, 1, int(extra and i == 0))) for i, v in enumerate(x))
    s.extend([ZERO] * b)
    p.extend([ZERO] * r)
    for j, ((u, v), z) in enumerate(zip(edges, mask, strict=True)):
        c, h = first+j, first+b+j
        s.append((c, h, (0, 0, z if broken else 1, 0)))
        active = 1 if broken else z
        test = (0, active, active, 0) if kind == "xor" else (0, 0, 0, active)
        p.append((2+u, 2+v, test))
    p.extend((0, first+b+j, (0, 1, 0, 1)) for j in range(b))
    return encode(s, p)


def base_checks(r, edges):
    b = len(edges)
    m = 2 + r + 2*b
    q = 2 * (m-1).bit_length() + 4
    start = (0,) * m
    mid = (0, 1) + (0,)*(m-2)
    data_slots = [(3+i)*q - 3 for i in range(r)]
    count = 0
    for kind in ("xor", "and"):
        one = fixed((0,)*r, edges, (0,)*b, kind)
        mask_slots = [(m+3+r+j)*q - d for j in range(b)
                      for d in ((3, 2) if kind == "xor" else (1,))]
        for mask in words(b):
            table = {}
            for x in words(r):
                printout = fixed(x, edges, mask, kind)
                controls = tuple(z for z in mask for _ in range(2 if kind == "xor" else 1))
                assert_slots(one, printout, data_slots + mask_slots, x + controls)
                active = [(i,j) for (i,j), z in zip(edges, mask) if z]
                fail = any((x[i] ^ x[j]) if kind == "xor" else (x[i] & x[j])
                           for i,j in active)
                graph, other = replay(m, printout)
                red = (1,0) + x + (0,)*(2*b)
                assert graph == {(start, mid)} | (set() if fail else {(mid, red)})
                assert other == ({mid} if fail else {red})
                table[x] = next(iter(other))[0]
                count += 1
            if len({i for e in active for i in e}) == 2 * len(active):
                for cut in range(1 << r):
                    k = sum((cut >> i ^ cut >> j) & 1 for i,j in active)
                    assert rank(table, cut, range(r)) == 1 << k
    return count


def controls():
    # Deliberately leave the test live and disable feedback on a failed edge.
    graph, other = replay(6, fixed((1,0), [(0,1)], (0,), "xor", broken=True))
    assert len(graph) == 2 and sorted(v[0] for v in other) == [0,0,1]
    free = {}
    for x in words(6):
        data = fixed(x, [(0,1)], (1,), "and", extra=True)
        graph, other = replay(10, data)
        if x[:2] == (1,1):
            assert sorted(v[0] for v in other) == [0,1,1]
            assert sum(v[0] != u[0] for v,u in graph) % 2 == 0
            free[x[2:]] = int(x[2:4] == x[4:])
        else:
            assert sorted(v[0] for v in other) == [1,1,1]
    assert rank(free, 3, range(4)) == 4
    assert rank(dict.fromkeys(free, 0), 3, range(4)) == 0
    # Append a tag. Each output may also need its own site, for at most four inputs.
    for x in words(2):
        m = 6
        rs = list(records(m, fixed(x, [(0,1)], (1,), "xor")))
        maps = []
        for block in (rs[:m], rs[m:]):
            side = {}
            for v in words(m+1):
                out = tuple(tab[2*v[i]+v[j]] for i,j,tab in block)
                side[v] = ((1-v[0],) + v[1:]) if v[-1] else out + (0,)
            maps.append(side)
        s, p = maps
        mutual = [(u,v) for u,v in s.items() if p[v] == u]
        assert sum(u[-1] and u[0] == 0 for u, v in mutual) == 1 << (m-1)
        assert sum(u[-1] and u[0] == 1 for u, v in mutual) == 1 << (m-1)
        other = [v for v in s if any(v) and (s[p[v]] == v) != (p[s[v]] == v)]
        assert len(other) == 1 and other[0][0] == (x[0] == x[1])


def transcript(k, t, rows):
    # Columns are grouped as left data, right data and active mask.
    n = 1 << k
    def apply(a):
        return sum(((a & row).bit_count() % 2) << j for j, row in enumerate(rows))

    a = [apply(u) for u in range(n)]
    b = [apply(v << k) for v in range(n)]
    c = [apply(z << (2*k)) for z in range(n)]
    diag = {a[w] ^ b[w]: w for w in range(n)}
    z = max((i for i in range(n) if c[i] in diag), key=int.bit_count)
    w = diag[c[z]]
    ker = []
    for y in range(n):
        p, q = z & y, y & ~z
        if not (c[q] ^ a[p] ^ b[p]) and not a[p]:
            assert not q and not a[y] and not b[y]
            ker.append(y)
    assert len(ker) >= 1 << max(0, k-2*t)
    for u in ker:
        for v in ker:
            assert not (a[w ^ u] ^ b[w ^ v] ^ c[z])
            assert ((u ^ v) & z == 0) == (u == v)


if __name__ == "__main__":
    examples = [(2, [(0,1)]), (3, [(0,1),(1,2)]), (4, [(0,1),(2,3)])]
    total = sum(base_checks(r, es) for r, es in examples)
    controls()
    tests = 0
    for size, depth in [(1,1), (2,1), (3,1), (2,2)]:
        for matrix in product(range(1 << (3*size)), repeat=depth):
            transcript(size, depth, matrix)
            tests += 1
    rng = Random(37)
    for size in (5,6,7,8):
        for depth in (1,2,3):
            for _ in range(10):
                transcript(size, depth, [rng.getrandbits(3*size) for _ in range(depth)])
    print(f"fixed descriptions={total}, mixed and cycle controls passed")
    print(f"transcripts={tests} exhaustive + 120 seeded")
