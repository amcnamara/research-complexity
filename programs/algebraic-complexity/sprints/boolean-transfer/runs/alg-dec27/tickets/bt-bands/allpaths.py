"""Controls for allpaths.md. All arithmetic in test circuits is binary."""
from functools import cache
from itertools import combinations, product
from math import comb
from random import Random


def parity(items):
    return sum(items) % 2


def grid(h, w):
    return [(v, v+step) for v in range(h*w) for step in (1, w)
            if (step == 1 and v % w < w-1) or (step == w and v+w < h*w)]


@cache
def selector(weight, cap, pos):
    return tuple(b for b in range(weight) if
                 parity(comb(ell, pos)*comb(b, ell) for ell in range(pos, cap)))


@cache
def cap_coefficients(d, budget):
    # Direct mixed differences (11), accumulated modulo 2 by cap vector.
    result = set()
    for ends in combinations(range(1, budget+1), d):
        t = tuple(x-y for x, y in zip(ends, (0, *ends)))
        for signs in product(*[(0, 1) if x > 1 else (0,) for x in t]):
            j = tuple(x-y for x, y in zip(t, signs))
            result.symmetric_difference_update([j])
    return sorted(result)


def base(edges, x, a):
    inc = [[e for e in edges if v in e] for v in range(len(x))]
    loc = [(u, inc[u].index(e), v, inc[v].index(e))
           for e in edges for u, v in (e,)]
    total = 0
    for cap in cap_coefficients(len(x), a*len(x)):
        # Blank or even individual selector weights kill the unary factor.
        positions = [[c for u in range(j) if len(c := selector(len(x[v]), j, u)) % 2]
                     for v, j in enumerate(cap)]
        for chosen in product(*positions):
            total ^= all(parity(x[u][i][r] == x[v][j][s]
                                for i in chosen[u] for j in chosen[v])
                         for u, r, v, s in loc)
    return total


def target(edges, x):
    inc = [[e for e in edges if v in e] for v in range(len(x))]
    return parity(all(choice[u][inc[u].index(e)] == choice[v][inc[v].index(e)]
                      for e in edges for u, v in (e,)) for choice in product(*x))


def average():
    edges = grid(2, 2)
    rng = Random(271227)
    cases = 0
    options = list(product(range(3), repeat=2))
    positives = big = 0
    for a in (1, 2, 3):
        for _ in range(80):
            w = [1]*4
            for _ in range(4*(a-1)):
                w[rng.randrange(4)] += 1
            if cases % 11 == 0:
                w[rng.randrange(4)] = 0
            x = [sorted(rng.sample(options, n)) for n in w]
            truth = target(edges, x)
            assert base(edges, x, a) == truth
            positives += truth
            big += max(w) > a
            cases += 1
    assert big and positives
    print("average bound cases, over local cap, positive:", cases, big, positives)

    # The extras have just one nondefault edge, so all corrections vanish.
    for w in (2, 4):
        x = [[(0, 0)] + [(j+(w-1)*color, 0) for j in range(1, w)]
             for color in (0, 1, 1, 0)]
        assert target(edges, x) == 1 and base(edges, x, w-1) == 0
    for w in (2, 4, 8, 16, 32):
        assert all(len(selector(w, j, u)) % 2 == 0
                   for j in range(1, w) for u in range(j))
    print("grid failures at weights 2 and 4, unary cancellation through 32")


def families(h, w):
    edges = grid(h, w)
    for bits in range(1 << len(edges)):
        adj = [[] for _ in range(h*w)]
        for i, (x, y) in enumerate(edges):
            if bits >> i & 1:
                adj[x].append(y)
                adj[y].append(x)
        if any(len(s) > 2 for s in adj):
            continue
        paths = []
        for v, ns in enumerate(adj):
            if len(ns) == 1:
                p = [v, ns[0]]
                while len(adj[p[-1]]) == 2:
                    p.append(next(x for x in adj[p[-1]] if x != p[-2]))
                if p[0] < p[-1]:
                    paths.append(tuple(p))
        if any(len(p) < 3 for p in paths):
            continue
        if sum(len(p)-1 for p in paths) == bits.bit_count():
            yield tuple(paths)


def low_masks(q, k):
    """Binary weights for evaluating squarefree coefficients 1 through k."""
    out = [int(1 <= s.bit_count() <= k) for s in range(1 << q)]
    for i in range(q):
        for s in range(1 << q):
            if not s >> i & 1:
                out[s] ^= out[s | (1 << i)]
    return [i for i, bit in enumerate(out) if bit]


def signature(layout):
    return {z: frozenset((x, y)) for path in layout
            for x, z, y in zip(path, path[1:], path[2:])}


def base_on_path(x):
    # On a path, nonpath edges contribute redundant unary factors when a=1.
    return (all(v.bit_count() % 2 for v in x) and
            all((u & v).bit_count() % 2 for u, v in zip(x, x[1:])))


@cache
def integrated_path(internal, q, k):
    rows = low_masks(q, k)
    return tuple(tuple(parity(base_on_path((1 << a, *middle, 1 << b))
                               for middle in product(rows, repeat=internal))
                       for b in range(q)) for a in range(q))


def test_layouts(q):
    # Small 3 by 2 analogue, q in (3,4), k=2, a=1. Every tall path has
    # exactly one intermediate row. At these parameters each pool
    # has a single code and two nondefault bits are used.
    k = 2
    layouts = list(families(3, 2))
    sigs = [signature(x) for x in layouts]
    low = low_masks(q, k)
    assert parity((s & 1) ^ ((s >> 1) & 1) for s in low) == 0  # U_v
    for idx, a in enumerate(sigs):
        for jdx, b in enumerate(sigs):
            # Absent or differently paired internal vertices have no
            # enabled nondefault pair coordinate. At a new internal vertex
            # (13) vanishes upon integration, checked just above.
            if idx != jdx:
                assert (any(b.get(v) != value for v, value in a.items())
                        or set(b) - set(a))
    entries = changed = 0
    for layout, sig in zip(layouts, sigs):
        if not layout:
            continue
        paths = [integrated_path(len(path)-2, q, k) for path in layout]
        tall = [path for path in layout if path[0]//2 == 0 and path[-1]//2 == 2]
        shared = next((i for i in tall[0] if i//2 == 1), None) if tall else None
        marked = shared if tall else next(iter(sig))
        cells = list(sig)
        for choice in product(range(q), repeat=2*len(layout)):
            pins = list(zip(choice[::2], choice[1::2]))
            actual = int(all(a == b for a, b in pins))
            prior = int(all(mat[a][b] for mat, (a, b) in zip(paths, pins)))
            # Direct evaluation of the two matrix product corrections at
            # all common settings. With single-code classes, summing over
            # transmitted indices selects the lower endpoint's column.
            response = 0
            for masks in product(low, repeat=len(cells)):
                values = dict(zip(cells, masks))
                if not all(v & 2 for x, v in values.items() if x != marked):
                    continue
                local = values[marked]
                if local & 6 != 6:
                    continue
                # A shared table appears twice, a filler only once.
                bits = int(local & 6 == 6)
                if shared is not None:
                    bits *= bits
                response ^= bits * (prior ^ actual)
            assert prior ^ response == actual
            entries += 1
            changed += response
    assert (changed > 0) == (q == 4)
    print("alphabet, layouts including empty, aggregate entries, corrections:", q, len(layouts),
          entries, changed)


def classes_and_switches():
    # Two transitions of groups on three simultaneous paths with
    # distinct endpoint matrices. Here q=5, k=2, two codes per path.
    q, k = 5, 2
    rng = Random(2712)
    low = low_masks(q, k)
    classes = [(0, 1), (2, 3), (4,)]
    codes = {u: (i, j) for i, c in enumerate(classes) for j, u in enumerate(c)}

    @cache
    def paired(left, right):
        if any(codes[u][0] != codes[v][0] for u, v in zip(left, right)):
            return 0

        def mon(s, key):
            choices = [1 + 2*i + codes[u][1] for i, u in enumerate(key)]
            if len(key) == 1:
                choices.append(3)  # padding
            return int(all(s >> pos & 1 for pos in choices))
        return parity(mon(s, left) * mon(s, right) for s in low)

    values = list(product(range(q), repeat=3))
    for count in range(32):
        matrices = [[[rng.randrange(2) for _ in range(q)] for _ in range(q)]
                    for _ in range(3)]
        a = rng.choice(values)
        b = rng.choice(values)
        state = {u: int(all(mat[row][col] for mat, row, col in zip(matrices, a, u)))
                 for u in values}
        for groups in (((0, 1), (2,)), ((0,), (1, 2))):
            state = {v: parity(c and all(paired(tuple(u[i] for i in block),
                                                tuple(v[i] for i in block))
                                           for block in groups)
                               for u, c in state.items()) for v in values}
        assert state[b] == all(mat[u][v] for mat, u, v in zip(matrices, a, b))
    print("class partitions and regrouping: 32 matrix products")


if __name__ == "__main__":
    average()
    test_layouts(3)
    test_layouts(4)
    classes_and_switches()
