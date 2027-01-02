"""Two levels. Exact corner interpolation, damaged trades and full-cube readings."""
from fractions import Fraction as Q
from itertools import combinations, product, accumulate
from math import ceil, floor
from random import Random


def g(t):
    return (t - 1) * (t - 2) // 2


def interpolate(c, a, k, u):
    """One monomial, both banks. Even k. All genuine correction corners use c."""
    lam = Q(a, 2 * c)
    n = 2 * ceil(k * u / 4)
    assert -k <= n <= k and 0 <= n - k * u / 2 < 2
    section = [(c * (1 + u) / 2, c * (1 - u) / 2)] * k + [(0, 0)] * k
    target = [(a, a)] * k + [(a, 0)] * ((k + n) // 2) + [(0, a)] * ((k - n) // 2)
    assert sum(p - m for p, m in target) == n * a
    coords = [((t - lam * s) / (1 - lam)) / c
              for st, tt in zip(section, target) for s, t in zip(st, tt)]
    assert all(0 <= x <= 1 for x in coords)
    assert sum(coords[::2]) >= sum(coords[1::2])
    # Use the intervals of a single shifting origin. Integer endpoints of
    # successive prefixes differ by one or zero on every interval.
    pos = [x if j % 2 == 0 else 1 - x for j, x in enumerate(coords)]
    partial = list(accumulate(pos, initial=Q(0)))
    endpoints = sorted({Q(0), Q(1)} | {(-p) % 1 for p in partial})
    avg = [Q(0)] * len(coords)
    for lo, hi in zip(endpoints, endpoints[1:]):
        left = [floor(p + lo) for p in partial]
        digits = [y - x for x, y in zip(left, left[1:])]
        corner = [d if j % 2 == 0 else 1 - d for j, d in enumerate(digits)]
        assert set(corner) <= {0, 1} and sum(corner[::2]) >= sum(corner[1::2])
        for j, hit in enumerate(corner):
            if hit:
                avg[j] += hi - lo
    assert avg == coords
    for j, (st, tt) in enumerate(zip(section, target)):
        for i in (0, 1):
            assert lam * st[i] + (1 - lam) * c * avg[2*j+i] == tt[i]
    return len(endpoints) - 1


def scalar_checks():
    tests = 0
    for low, high in ((0, 1), (9, 10), (2, 257), (101, 2048)):
        for u in (Q(-1), Q(-19, 23), Q(-1, 127), Q(0), Q(3, 8), Q(1)):
            tests += interpolate(1 << high, 1 << low, 32, u)
    rng = Random(312)
    bad = 0
    for m in range(1, 7):
        keys = [()] + [(i,) for i in range(m)] + list(combinations(range(m), 2))
        k = 8 * len(keys)
        for _ in range(64):
            u = {e: Q(rng.randrange(-127, 128), 127) for e in keys}
            rounded = {e: 2 * ceil(k * val / 4) for e, val in u.items()}
            for x in product((0, 1), repeat=m):
                active = [e for e in keys if all(x[i] for i in e)]
                if sum(u[e] for e in active) < Q(-1, 2):
                    assert sum(rounded[e] for e in active) < 0
                    bad += 1
    return tests, bad


def route(m, available, adjacent):
    # Distinct variables j get disjoint sets of helpers.
    routing = {}
    for j in range(m):
        todo = set(range(j+1))
        while todo:
            v = max((a for a in sorted(available) if adjacent(j, a)),
                    key=lambda a: sum(adjacent(i, a) for i in todo))
            hit = {i for i in todo if adjacent(i, v)}
            assert 2 * len(hit) >= len(todo)
            for i in hit:
                routing[i, j] = v
            available.remove(v)
            todo -= hit
    return routing


def graph_checks():
    rng = Random(7140)
    count = 0
    for l in (128, 256, 512, 1024):
        m = max(3, int(l ** (2/3) / 16))
        # Adversarial deletion includes all reference-reference edges.
        missing = set(combinations(range(m), 2))
        for i in range(m):
            missing.update((i, v) for v in rng.sample(range(m, l-2), l//16))
        routes = route(m, set(range(m, l-2)), lambda i, v: (i, v) not in missing)
        owners = {}
        for (i, j), v in routes.items():
            assert owners.setdefault(v, j) == j
            assert (i, v) not in missing and (j, v) not in missing
            count += 1
    return count


def physical():
    # Reduced scales. All same-axis edges and all direct interactions lost.
    m, l, copies = 3, 9, 16
    block = {(0, 3), (2, 4), (1, 6)}
    path = route(m, set(range(m, l-2)), lambda i, v: (i, v) not in block)
    assert len(set(path.values())) == 4
    keys = [None] + sorted(path)
    k = 8 * len(keys)
    # Labels in each polarity have private fillers indexed by a translate.
    shift = 2*l*copies
    occupied = set()
    def trades(i, j, s, t, num):
        assert i != j and (i, j) not in block
        left, right = (2*i + s)*copies, (2*j + t)*copies
        edges = []
        for u, v in product(range(copies), repeat=2):
            a, b = left + u, right + v
            if (a + b) % 4 == 0:
                continue
            for f, h, z in ((a, b, 1), (a+shift, b+shift, 1),
                            (a, b+shift, -1), (a+shift, b, -1)):
                edge = tuple(sorted((f, h)))
                assert edge not in occupied
                occupied.add(edge)
                edges.append((f, h, z))
            if len(edges) == 4*num:
                return edges
        raise ValueError("not enough unused copies")

    pieces, penalties = {}, []
    pieces[None] = [trades(l-2, l-1, s, t, 2*k) for s, t in product((0, 1), repeat=2)]
    for (i, j), v in path.items():
        pieces[i, j] = [trades(i, v, 1, 1, 2*k)]
    for v in sorted(set(path.values())):
        js = [j for (_, j), h in path.items() if h == v]
        assert len(set(js)) == 1
        for s in (0, 1):
            penalties += trades(js[0], v, s, 1-s, k*len(js))
    c, a, base = 2**257, 2**5, 2**300
    checked = 0
    for subset in product((0, 1), repeat=m):
        coeff = {None: 1}
        for i, j in path:
            coeff[i, j] = -subset[i] if i == j else subset[i]*subset[j]
        for mode in ("section", "target"):
            sums, array, dep = {}, {}, {}
            def add(e, p, b):
                f, h, z = e
                if z < 0:
                    p, b = b, p
                assert p in (0, a, c) and b in (0, a, c)
                assert ((base + p) ^ base) == p and ((base + b) ^ base) == b
                for label in (f, h):
                    sums[label] = sums.get(label, 0) + p - b
                if p != b:
                    array[f, h] = p - b
            for e in penalties:
                add(e, c, 0)
            for key in keys:
                u = coeff[key]
                if mode == "section":
                    fields = [(c * (u == 1), c * (u == -1))]*k + [(0, 0)]*k
                else:
                    n = 2*ceil(Q(k*u, 4))
                    fields = [(a, a)]*k + [(a, 0)]*((k+n)//2) + [(0, a)]*((k-n)//2)
                dep[key] = sum(p-b for p, b in fields)
                for group in pieces[key]:
                    for num, e in enumerate(group):
                        add(e, *fields[num//4])
            assert not any(sums.values())
            for x in product((0, 1), repeat=l):
                hit = {i for i in range(shift) if (i//copies)%2 == x[i//(2*copies)]}
                loss = sum(val for (f, h), val in array.items() if f in hit and h in hit)
                intended = g(sum(x[i]*subset[i] for i in range(m))) * dep[None]
                total = intended
                for (i, j), v in path.items():
                    d = dep[i, j]
                    total += (k*c-d)*x[j]*(1-x[v]) + k*c*x[v]*(1-x[j])
                    if i != j:
                        total += d*g(x[v] + 1-x[j] + x[i])
                assert loss == total >= 0
                if all(x[v] == x[j] for (_, j), v in path.items()):
                    assert loss == intended
                checked += 1
    return len(occupied), checked


if __name__ == "__main__":
    print("correction corners and strict tests", scalar_checks())
    print("routed pairs", graph_checks())
    print("disjoint edges and full readings", physical())
