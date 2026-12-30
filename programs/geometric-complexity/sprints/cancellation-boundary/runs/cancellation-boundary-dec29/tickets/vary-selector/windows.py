"""Finite geometry tests for the universal addition. Python 3, no dependencies."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from random import Random


def cube(n):
    return product((0, 1), repeat=n)


def cor(x):
    return tuple(x) + tuple(i*j for i, j in combinations(x, 2))


def minus(u, v):
    return tuple(a-b for a, b in zip(u, v, strict=True))


def delta(x, y, u, v):
    return minus(minus(x, y), minus(u, v))


def dot(u, v):
    return sum(a*b for a, b in zip(u, v, strict=True))


def project(r, n, keep, switch):
    """A linear readout on all coordinates. Optional change of cut reference."""
    edges = dict(zip(combinations(range(n), 2), r[n:], strict=True))

    def pair(i, j):
        return edges[tuple(sorted((i, j)))]

    def cut(i, j):
        return r[i]+r[j]-2*pair(i, j)

    pivot = keep[0]
    singles = tuple(cut(i, pivot) if switch and i != pivot else r[i] for i in keep)
    # After switching reference, the old reference is in the pivot slot.
    def new_cut(i, j):
        return r[keep[j]] if switch and i == 0 else cut(keep[i], keep[j])

    pairs = tuple(Fraction(singles[i]+singles[j]-new_cut(i, j), 2)
                  for i, j in combinations(range(len(keep)), 2))
    return singles+pairs


def locate(samples, k):
    """Select six given incidences. No face or objective search."""
    a, b = k+1, 2*k+4
    slices = defaultdict(lambda: defaultdict(list))
    for word in samples:
        slices[word[a+b:]][word[a:a+b]].append(word[:a])
    tail = max(slices, key=lambda t: sum(map(len, slices[t].values())))
    grid = slices[tail]
    assert sum(map(len, grid.values())) >= 2*(1 << b)
    seen = defaultdict(list)
    for col, rows in grid.items():
        for pair in combinations(sorted(rows), 2):
            seen[pair].append(col)
            if len(seen[pair]) == 3:
                return pair, seen[pair], tail
    raise AssertionError("missing rectangle")


def inspect(samples, k, transfer=None, scores=()):
    rows, cols, tail = locate(samples, k)
    abc = [[r+c+tail for c in cols] for r in rows]
    source = [[cor(x) for x in row] for row in abc]
    terminal = [[cor(samples[x]) for x in row] for row in abc]
    n = len(abc[0][0])
    assert len({x for row in terminal for x in row}) == 6
    diff = minus(*rows)
    ds = [minus(cols[i], cols[0]) for i in (1, 2)]
    assert all((v, w) not in ((1, -1), (-1, 1)) for v, w in zip(*ds))
    out = []
    for j in (1, 2):
        def four(arr):
            return delta(arr[0][j], arr[1][j], arr[0][0], arr[1][0])
        u, v = four(source), four(terminal)
        exp = {(i, len(diff)+l): x*y for i, x in enumerate(diff)
               for l, y in enumerate(ds[j-1])}
        assert u == (0,)*n + tuple(exp.get(ij, 0) for ij in combinations(range(n), 2))
        assert all(dot(s, u) == 0 for s in scores)
        if transfer is not None:
            assert transfer(u) == v
        out.append(v)
    a, b = out
    i, j = next((i, j) for i, j in combinations(range(len(a)), 2)
                if a[i]*b[j] != a[j]*b[i])
    det = a[i]*b[j]-a[j]*b[i]
    sign = 1 if det > 0 else -1
    M = 8
    for s in range(M+1):
        x, y = sign*(6*s*b[j]+3*a[j]), sign*(-6*s*b[i]-3*a[i])
        assert max(abs(x), abs(y)) <= 12*M+6
        vals = [x*(t*a[i]+t*t*b[i])+y*(t*a[j]+t*t*b[j]) for t in range(M+1)]
        assert max(vals) == 3*abs(det)*s*s == vals[s]
    return abs(det)


def register_examples():
    total = 0
    for n, k in ((5, 0), (8, 1), (11, 2)):
        for spare in combinations(range(n), k):
            keep = tuple(i for i in range(n) if i not in spare)
            weights = [0]*n
            for i in keep[:2**k-1]:
                weights[i] = 1
            for j, i in enumerate(spare):
                weights[i] = -2**j
            square = tuple(-x*x for x in weights) + tuple(
                -2*x*y for x, y in combinations(weights, 2))
            linear = tuple(weights)+(0,)*(len(square)-n)
            changed = tuple(2*x+y for x, y in zip(square, linear))
            for switch in (False, True):
                def read(x):
                    return project(x, n, keep, switch)
                samples = {}
                for x in cube(n):
                    d = dot(weights, x)
                    y = tuple(x[i] ^ (x[keep[0]] if switch and i != keep[0] else 0)
                              for i in keep)
                    if d == 0:
                        assert read(cor(x)) == cor(y)
                        samples[x] = y
                    else:
                        assert -d*d < 0 and -2*d*d+d < 0
                assert len(set(samples.values())) == len(samples) == 2**(n-k)
                inspect(samples, k, read, [square, changed])
                total += 1
    print(total, "register and selector tests with two exposures per face")


def arbitrary_lists():
    # These bijections need not be exposed, or even linear.
    rng = Random(217)
    dets = set()
    for n, k in ((9, 1), (11, 2), (15, 3)):
        domain = list(cube(n))
        for _ in range(16):
            words = rng.sample(domain, 2**(n-k))
            dets.add(inspect(dict(zip(words, cube(n-k), strict=True)), k))
    # Eight vertices can already support a dependence.
    for col in zip(*(cor(x) for x in cube(3))):
        assert sum((-1)**sum(x)*v for x, v in zip(cube(3), col)) == 0
    print(48, "arbitrary lists, minor magnitudes", sorted(dets), "and the parity dependence")


def short_cases():
    cnt = 0
    for n in range(2, 5):
        origin = list(cube(n))
        for q0, q1, q2, q3 in permutations(origin, 4):
            ds = [minus(cor(x), cor(q0)) for x in (q1, q2, q3)]
            h = [sum((1 << i)*a for i, a in enumerate(d[:n])) for d in ds]
            # Under the intended image the third difference is (1,1,1).
            for i in (0, 1):
                v = minus(ds[i], tuple(Fraction(h[i], h[2])*z for z in ds[2]))
                assert sum((1 << j)*z for j, z in enumerate(v[:n])) == 0
                w = (12, -3, -9)
                a = minus(tuple(int(j == i) for j in range(3)), (Fraction(h[i], h[2]),)*3)
                assert dot(a, w) == w[i]
            cnt += 1
    print(cnt, "ordered quadruples, including nonzero denominators and probe cancellation")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    register_examples()
    arbitrary_lists()
    short_cases()
