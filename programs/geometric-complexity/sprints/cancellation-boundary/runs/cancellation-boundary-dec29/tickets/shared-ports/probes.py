"""Finite checks of tied exits, the price grid and the edge-pricing escape."""

from collections import Counter
from itertools import product

BITS = (0, 1)


def masks(k):
    return [m for m in product(BITS, repeat=k) if (k - sum(m)) % 2 == 0 and any(m)]


def pins(m):
    off = iter([2, -2] * ((len(m) - sum(m)) // 2))
    return tuple(0 if v else next(off) for v in m)


def directions(m):
    first = m.index(1)
    for i in range(len(m)):
        if i != first:
            yield tuple(int(j == i) - m[i]*int(j == first) for j in range(len(m)))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def winning(rows, p, D):
    best = max(D*c + dot(y, p) for c, y in rows)
    return best, {y for c, y in rows if D*c + dot(y, p) == best}


def slice_rows(k):
    return [(-sum(i != x for i in y), y) for x in BITS for y in product(BITS, repeat=k)]


def check_chain(k):
    # Each linked pair of rows either pairs or uses two own exits.
    # Allow any common flag at a link, any endpoint flags, and any x.
    # Forbid all other row choices at linked ports by the paper's penalty.
    best = {}
    for x in product(BITS, repeat=k):
        for ends in product(BITS, repeat=k+1):
            hard = sum(int(ends[i] != x[i]) + int(ends[i+1] != x[i]) for i in range(k))
            for y in product(BITS, repeat=k):
                score = -(k+1)*hard - sum(a != b for a, b in zip(x, y))
                if y not in best or score > best[y][0]:
                    best[y] = (score, {x})
                elif score == best[y][0]:
                    best[y][1].add(x)
    for y, (score, choices) in best.items():
        optimum = max(c for c, v in slice_rows(k) if v == y)
        assert score == optimum
        assert choices == {(b,)*k for b in BITS if -sum(i != b for i in y) == optimum}


def check_faces(k):
    D = 16*k
    rows = slice_rows(k)
    tests = 0
    for m in masks(k):
        pivot = m.index(1)
        for ts in product((-1, 1), repeat=k-1):
            delta = tuple(sum(a*b for a, b in zip(ts, v)) for v in zip(*directions(m)))
            assert dot(delta, m) == 0
            p = tuple(D*c + t for c, t in zip(pins(m), delta))
            endpoints = {tuple(b if m[i] else int(p[i] > 0) for i in range(k)) for b in BITS}
            value, tied = winning(rows, p, D)
            assert tied == endpoints and len(tied) == 2
            for s in (-2, -1, 0, 1, 2):
                probe = list(p)
                probe[pivot] += s
                v, opt = winning(rows, probe, D)
                assert v == value + max(0, s)
                assert opt == {y for y in tied if not s or y[pivot] == int(s > 0)}
                tests += 1
    return tests


def check_edges(k):
    # Each arc from i to j becomes a bipartite edge from row i to column j.
    # Enumerate perfect matchings, retaining both parallel choices.
    arcs = [[] for _ in range(2*k + 4)]
    start, sink = 0, 1
    arcs[sink].append((start, 0, 0))
    for b in BITS:
        v = 2 + b*(k+1)
        arcs[start].append((v, 0, 0))
        for i in range(k+1):
            arcs[v+i].append((v+i, 0, 0))
            if i < k:
                for y in BITS:
                    arcs[v+i].append((v+i+1, -int(b != y), y << i))
        arcs[v+k].append((sink, 0, 0))
    assert sum(map(len, arcs)) == 6*k + 7

    def enumerate_rows(i, cols, intercept, slope):
        if i == len(arcs):
            yield intercept, tuple((slope >> j) & 1 for j in range(k))
        else:
            for j, w, s in arcs[i]:
                if not cols & (1 << j):
                    yield from enumerate_rows(i+1, cols | (1 << j), intercept+w, slope+s)

    actual = Counter(enumerate_rows(0, 0, 0, 0))
    assert actual == Counter(slice_rows(k))
    return actual.total()


def check_normals(k):
    count = 0
    for u in product(range(-3, 4), repeat=k):
        scale = max(map(abs, u))
        hit = tuple(int(2*abs(x) >= scale) for x in u) if scale else None
        for m in masks(k):
            if hit != m:
                assert abs(u[m.index(1)]) <= 3*sum(abs(dot(u, b)) for b in directions(m))
                count += 1
    return count


def check_grid():
    # One block, all active. Add the support of a symmetric segment
    # along e_2 - e_3. The origin and the entire grid diagonal are tied.
    g, r, H = 1, 3, 3
    n = r - g
    N, A = 128*n*H, 256*n*g*H
    D = 4*r*(N+1)*A
    def q(i, j):
        return A*abs(i-j)
    total, good, worst = 0, 0, 0
    for i, j in product(range(1, N+1), repeat=2):
        gap = q(i+1, j) + q(i-1, j) + q(i, j+1) + q(i, j-1) - 4*q(i, j)
        assert gap >= 0
        total += gap
        worst = max(worst, gap)
        good += 32*gap <= A
    assert worst > A and 32*total <= A*N*N and good == N*(N-1)
    p = (-3*A, A, 2*A)
    w, tied = winning(slice_rows(3), p, D)
    assert len(tied) == 2
    for s in (-1, 1):
        probe = (p[0]+s, *p[1:])
        assert winning(slice_rows(3), probe, D)[0] + abs(p[1]-p[2]) == w + q(1, 2) + max(0, s)
    print("tangent grid:", N*N, "centers,", good, "pass,", N*N - good, "tied and rejected")


if __name__ == "__main__":
    for size in (1, 2, 3, 4):
        check_chain(size)
    print("link penalties and all tied bit extensions verified through four bits")
    print("probes:", sum(check_faces(k) for k in (3, 5)))
    print("perfect matchings:", sum(check_edges(k) for k in range(1, 8)))
    print("missed directions:", sum(check_normals(k) for k in (3, 4)))
    check_grid()
