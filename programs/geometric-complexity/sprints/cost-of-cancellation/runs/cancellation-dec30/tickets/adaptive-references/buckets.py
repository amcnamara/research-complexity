"""Finite test of the masks, parallel peeling and the guard (5)-(8).

This miniature has two incidences per key. It enumerates all support
patterns of size at most eight. The signed tape uses a dense private
directory and dense final broadcasts instead of sorting the short lists.
It does not test the asymptotic expander or sorting constants.
"""

from itertools import combinations, product

from walls import Q, Random, Wire, absolute, hinges, larger, norm, run, smaller, top
from modes import relay
from replay import sorter


def edges():
    # Three internally disjoint paths between buckets 0 and 1. The
    # shortest cycle has 10 edges, so any eight keys form a forest.
    for internal in (range(2, 6), range(6, 10), range(10, 15)):
        path = [0]+list(internal)+[1]
        yield from zip(path, path[1:])


I = list(edges())
BUCKET = [[v for v, edge in enumerate(I) if u in edge] for u in range(15)]
N = 36  # Two endpoints, two offsets, four lists of four, 16 table entries.
GRID = list(product(range(4), repeat=2))


def verify_subsets():
    hist = [0]*5
    for k in range(9):
        for keys in combinations(range(16), k):
            live = set(keys)
            bucket = [sum(61+v for v in group if v in live) for group in BUCKET]
            rounds = 0
            while live:
                rounds += 1
                read = {}
                for u, group in enumerate(BUCKET):
                    here = live.intersection(group)
                    assert bucket[u] == sum(61+v for v in here)
                    if len(here) == 1:
                        v = next(iter(here))
                        read.setdefault(v, bucket[u])
                assert read
                for v, t in read.items():
                    assert t == 61+v
                    for u in I[v]:
                        bucket[u] -= t
                    live.remove(v)
            assert not any(bucket)
            hist[rounds] += 1
    print('all', sum(hist), 'supports, round counts', hist)


def peel(C, requests, H):
    zero = 0*H
    # Directory tests at all keys are private and fixed.
    hit = [[(H-absolute(k-v*H)).pos() for v in range(16)] for k in requests]
    live = list(map(top, zip(*hit)))
    masked = [(x+4*h-2*H).pos() for x, h in zip(C, live)]
    bucket = [sum((masked[v] for v in group), zero) for group in BUCKET]
    answer = [zero]*16
    for _ in range(4):
        size = [sum((live[v] for v in group), zero) for group in BUCKET]
        single = [(H-absolute(n-H)).pos() for n in size]
        recovered, next_live = [], []
        for v, (i, j) in enumerate(I):
            first = smaller(live[v], single[i])
            second = smaller(live[v]-first, single[j])
            value = relay(bucket[i], 9*first)+relay(bucket[j], 9*second)
            answer[v] = answer[v]+value
            recovered.append(value)
            next_live.append(live[v]-first-second)
        for u, group in enumerate(BUCKET):
            bucket[u] = bucket[u]-sum((recovered[v] for v in group), zero)
        live = next_live
    # In particular a duplicated request gets the same data, even when
    # the two addresses came from different private lists.
    reads = [sum((relay(x, 3*bit) for x, bit in zip(answer, row)), zero)-2*H
             for row in hit]
    return reads, {g.key for g in masked}


def select(x, H, checks):
    best = top(x)
    d = [best-u for u in x]
    flags = [smaller(H, (2*H-4*r).pos()) for r in d]
    checks.append(Q(5, 2)*H-sum(flags, 0*H))
    _, path = sorter([i*H-5*b for i, b in enumerate(flags)], True)
    rows = [[i*H, relay(u, 12*H)] for i, u in enumerate(x)]
    for i, j, gap in path:
        bit = gap-(gap-H).pos()
        for k in range(2):
            step = relay(rows[i][k]-rows[j][k], 24*bit)
            rows[i][k] = rows[i][k]-step
            rows[j][k] = rows[j][k]+step
    return rows[:2], d


def design():
    tape = []
    w = [Wire(tape, 'x', i) for i in range(N)]
    C, lists = w[-16:], [w[i:i+4] for i in (4, 8, 12, 16)]
    H = Q(1, 10)*top(w[4:20]).pos()
    h = Q(1, 4)*H
    checks = [h, H-norm(C), 12*H-norm(w[4:20])]
    marked = [select(x, H, checks) for x in lists]
    squares = [list(product(marked[k][0], marked[k+1][0])) for k in (0, 2)]
    requests = [4*i+j for square in squares for ((i, _), (j, _)) in square]
    retrieved, masks = peel(C, requests, H)
    J, G, F = w[:2], w[:2], w[:2]
    for k, square in enumerate(squares):
        x, y = lists[2*k:2*k+2]
        a = w[2+k]
        border = top(x+y).pos()
        P = top(u+v+retrieved[4*k+j] for j, ((_, u), (_, v)) in enumerate(square))
        for side in range(2):
            for i, d in enumerate(marked[2*k+side][1]):
                row = top(t for xy, t in zip(GRID, C) if xy[side] == i)
                U = (x, y)[side][i]+top((y, x)[side])+row
                checks.append(larger(h-d, smaller(d-2*h, P-U)))
        J.append(a+border)
        G.append(a+larger(border, P))
        F.append(a+top([border]+[x[i]+y[j]+c for (i, j), c in zip(GRID, C)]))
    J, G = top(J), top(G)
    start = len(tape)
    original = 2*top(F)-top(reversed(F))
    last = set(hinges(tape, start))
    delta = -1*top(-1*d for d in checks)
    g = larger(J, smaller(G, J+800*delta.pos()))
    test = delta-Q(1, 10)*h
    out = g+(original-g-test.pos()).pos()
    return tape, out, original, g, test, requests, retrieved, masks, last


def cases():
    rng = Random(431)
    yield [-800, -500, 0, -1]+[400]*16+[20]*16
    yield [0]*N
    for z in range(70):
        x = [-40, -45, 0, z % 4]
        lists = []
        for _ in range(4):
            a = [400, 400, 370, 370]
            rng.shuffle(a)
            lists.append(a)
        if z % 2:
            lists[2:] = lists[:2]
        yield x+sum(lists, [])+[rng.randint(-2, 2) for _ in range(16)]
    for _ in range(42):
        yield [-40, -50, 0, 1]+[rng.randint(360, 400) for _ in range(16)]+[1]*16
        yield [rng.randint(-500, 500) for _ in range(N)]


def check():
    tape, out, original, g, test, keys, reads, masks, last = design()
    gaps = hinges(tape)
    covered, repeats, strict = 0, 0, 0
    for z, x in enumerate(cases()):
        vals, _, _, _, q, w = run(tape, x, out, gaps, z+320)
        F = vals[original.key]
        assert vals[g.key] <= F == vals[out.key]
        strict += int(vals[g.key] < F)
        if z == 0:
            assert vals[g.key] == 400 and F == 820
        if vals[test.key] <= 0:
            continue
        covered += 1
        assert vals[g.key] == F and not last.intersection(q.keys() | w.keys())
        H = Q(max(x[4:20]), 10)
        names = [int(vals[v.key]/H) for v in keys]
        assert all(k*H == vals[v.key] for k, v in zip(names, keys))
        assert [vals[v.key] for v in reads] == [x[-16+k] for k in names]
        repeats += int(len(set(names)) < len(names))
        assert {i for i, j in enumerate(sorted(masks)) if vals[j] > 0} == set(names)
    assert covered >= 70 and repeats >= 35
    print(len(gaps), 'hinges,', z+1, 'prices,', covered, 'covered,', repeats,
          'with duplicates,', strict, 'strict lower estimates outside')


if __name__ == '__main__':
    verify_subsets()
    check()
