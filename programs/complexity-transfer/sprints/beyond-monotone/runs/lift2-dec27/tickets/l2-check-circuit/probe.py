"""Independent tests of the AND restriction, nested NOTs and regular completion."""
from itertools import product, combinations


def ports(n):
    # Each edge of the path is named by its left endpoint.
    return [(v, tuple(zip(star, t))) for v in range(n)
            for star in [[e for e in (v-1, v) if 0 <= e < n-1]]
            for t in product(range(2), repeat=len(star))]


def row(ps, x):
    return sum(1 << i for i, (_, t) in enumerate(ps)
               if all(x[e] == j for e, j in t))


def col(ps, c, y):
    return sum(1 << i for i, (v, t) in enumerate(ps)
               if sum(y[e] >> j & 1 for e, j in t) % 2 == (c >> v & 1))


def path_test():
    # Two copies of the three-vertex path in an eight-vertex path.
    # Relays 2 and 5 must copy an address. Edge 3 between copies is idle.
    local, host = ports(3), ports(8)
    arows = [row(local, x) for x in product(range(2), repeat=2)]
    tables = list(product(range(4), repeat=2))
    bcols = [col(local, 2, y) for y in tables]
    pos = {w for w in range(256) if any(not r & ~w for r in arows)}
    neg = {w for w in range(256) if any(not w & ~c for c in bcols)}
    assert not pos & neg and len(pos | neg) < 256
    hrows = [row(host, x) for x in product(range(2), repeat=7)]
    weights = [col(host, 8, y).bit_count() for y in product(range(4), repeat=7)]
    assert all(r.bit_count() == 8 for r in hrows)
    assert all(col(host, 8, y).bit_count() == 14 for y in product((1, 2), repeat=7))
    print("raw columns of weight <= 8:", sum(w <= 8 for w in weights), "of", len(weights))

    # Encode a projected coordinate by a mask on the 16 block inputs.
    # Relays are constants. All idle addresses must be zero.
    owner = [0, 1, None, 2, 3, None, 4, 5]
    masks, fixed, relaxed = [0]*16, 0, 0
    for i, (v, t) in enumerate(host):
        if (3, 1) in t:
            continue
        if owner[v] is None:
            relaxed |= 1 << i
            if t[0][1] == t[1][1]:
                fixed |= 1 << i
        else:
            block, u = divmod(owner[v], 3)
            a = tuple(j for e, j in t if e != 3)
            j, = [l for l, (w, s) in enumerate(local)
                  if w == u and tuple(b for _, b in s) == a]
            masks[8*block+j] |= 1 << i
    assert all(m.bit_count() == 1 for m in masks)

    def image(x):
        return fixed | sum(mask for j, mask in enumerate(masks) if x >> j & 1)

    # Search directly over all 128 host rows, independent of the prescribed lift.
    def accepts(w):
        return any(not r & ~w for r in hrows)

    yes = no = gap = 0
    for x, y in product(range(256), repeat=2):
        w = image(x | y << 8)
        good = x in pos and y in pos
        assert accepts(w) == good
        if good:
            yes += 1
        elif x in neg or y in neg:
            no += 1
        else:
            gap += 1

    # Checking maximal negative products suffices for every downward subset.
    # In each active block vary both Bob cells. Use a new public mask per block.
    checked, false_positives = 0, 0
    for b, (center, labels) in enumerate([(1, [0, 1, 1]), (6, [0, 0, 1])]):
        for y, bad in zip(tables, bcols):
            x = image(bad << (8*b) | 255 << (8*(1-b)))
            assert not accepts(x)
            false_positives += accepts(x | relaxed)
            for c in range(256):
                if c.bit_count() % 2 == 0:
                    continue
                d = c ^ (1 << center)
                full = [0]*7
                full[4*b:4*b+3] = [y[j] for j in labels]
                for e in range(7):
                    if (d & ((1 << (e+1))-1)).bit_count() % 2:
                        full[e] ^= 3
                assert not x & ~col(host, c, full)
                checked += 1
    assert false_positives
    print("AND yes/no/gap:", yes, no, gap, "negative witnesses:", checked,
          "broken relay false positives:", false_positives, "of 32")


def trace_test():
    # Four blocks: 01,11 are positive, 00 is negative, 10 is free.
    def run(x, mode, forced=None):
        low = [u & 1 for u in x]
        h = x.count(3)
        g = int(h >= 3) if mode == 0 else low[0]
        a = 1 - (g if forced is None else forced[0])
        p = int(h == 4 or (a and h >= 2)) if mode == 0 else a
        b = 1 - (p if forced is None else forced[1])
        out = (all(low) or (all(x) and a and b)) if mode == 0 else (b and all(low[1:]))
        return (g, p), bool(out)

    words = list(product(range(4), repeat=4))
    for mode in (0, 1):
        checked = unsafe = 0
        for z in words:
            rank, accept = run(z, mode)
            if all(w & 1 for w in z):
                assert accept
            if 0 in z:
                assert not accept
            for x in words:
                if any(u & ~v for u, v in zip(x, z)):
                    continue
                actual, value = run(x, mode)
                tests, output = run(x, mode, forced=rank)
                guard = output and all((not a or b) for a, b in zip(rank, tests))
                assert actual <= rank
                assert guard == (rank == actual and value)
                unsafe += all(u & 1 for u in z) and 0 in x and output
                checked += 1
        assert checked == 3**8
        if mode:
            assert unsafe > 0
        print("mode", mode, "comparable pairs:", checked, "unsafe unguarded outputs:", unsafe)
    chain = [run((1,)*i + (3,)*(4-i), 0)[0] for i in range(5)]
    assert chain == [(1,1), (1,0), (0,1), (0,0), (0,0)]
    print("nested producer chain:", chain)


def completion_test():
    # Start with disjoint K4 copies with one subdivided edge each.
    # Vary the parity and the number of spare core vertices.
    cases = 0
    for r in (1, 2, 4, 8):
        for v in range(25*r+17, 25*r+49):
            edges = set()

            def add(i, j):
                uv = min(i,j), max(i,j)
                assert i != j and uv not in edges
                edges.add(uv)

            for i in range(0, 5*r, 5):
                for a,b in combinations(range(i, i+4), 2):
                    if (a,b) == (i,i+1):
                        add(a,i+4)
                        add(b,i+4)
                    else:
                        add(a,b)
            n = 5*r
            if (v-n) % 2:
                a,b = min(edges)
                edges.remove((a,b))
                add(a,n)
                add(b,n)
                n += 1
            stubs = [w for w in range(n) for _ in range(4-sum(w in e for e in edges))]
            core = list(range(n,v))
            h = len(core)//2
            for i, u in enumerate(core):
                add(u,core[i-1])
                if i < h:
                    add(u,core[i+h])
            for u,w in zip(stubs,core):
                add(u,w)
            left = core[len(stubs):]
            assert len(left) >= 12 and len(left) % 2 == 0
            a = len(left)//2
            mate = {}

            def augment(x, seen):
                for y in left[a:]:
                    if y not in seen and (x,y) not in edges:
                        seen.add(y)
                        if y not in mate or augment(mate[y], seen):
                            mate[y] = x
                            return True
                return False

            for x in left[:a]:
                assert augment(x, set())
            for y,x in mate.items():
                add(x,y)
            assert len(edges) == 2*v and all(sum(x in e for e in edges) == 4 for x in range(v))
            cases += 1
    print("regular completions:", cases)


if __name__ == "__main__":
    path_test()
    trace_test()
    completion_test()
