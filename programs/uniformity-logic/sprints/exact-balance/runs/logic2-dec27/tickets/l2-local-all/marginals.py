"""Two controls for the residual profiles on the very same order."""

from collections import Counter
from itertools import combinations
from packing import base_tree, grow
from pieces import full
from profiles import cycle, edge, profile, union, valid
from regions import pad, parts
from support import cycles_at


def sparse(q):
    g = base_tree()
    edge(g, 10, 14)
    if q:
        edge(g, 12, 18)
    g = grow(g, [16, 20])
    caps = [x for x in range(10, 22) if len(g[x]) == 1]
    return pad(g, caps + ([12, 18] if q else []))


def dense(n, p):
    g = base_tree()
    for x, y in [(10, 14), (11, 16), (12, 18), (13, 20), (15, 19), (17, 21)]:
        if not (n and x == 15):
            edge(g, x, y)
    g = grow(g, [10, 20])
    caps = [x for x in range(10, 22) for _ in range(3-len(g[x]))]
    if p:
        caps.remove(11)
    return pad(g, caps)


def toggle(g, s):
    h = union(g, cycle(9))
    edge(h, 24 if s else 22, len(g))
    assert valid(h)
    return h


def record(g, x):
    name = profile(g, x)
    a, b = name.split('-')
    # The lateral and saturation bits also count lowercase and full cases.
    lateral = bool(set(a) - {'N'})
    saturation = 'S' in b or 'V' in b
    return (len(g[x]), a, b, lateral, saturation)


def bits(a, b, lateral, saturation):
    return tuple(x in a for x in "NPQpq") + tuple(x in b for x in "GSUV") + (
        lateral, saturation)


def test(units, first, target, rings, extra, pairwise):
    roots = []
    rows = [[], []]
    size = 0
    for g, on in zip(units, first, strict=True):
        u, v = toggle(g, on), toggle(g, not on)
        assert len(list(parts(u))) == len(list(parts(v))) == 1
        for x in range(len(u)):
            assert cycles_at(u, x) == cycles_at(v, x)
            assert (profile(u, x) != profile(v, x)) == (x == 0)
        assert profile(u, 0).endswith('-GS' if on else '-G')
        assert profile(u, 0).split('-')[0] == profile(v, 0).split('-')[0]
        roots.append(size)
        size += len(u)
        rows[0].append(u)
        rows[1].append(v)
    hosts = [union(*row, *[cycle(7)]*rings, cycle(extra)) for row in rows]
    books = [{}, {}, {}, {}]
    support_names, opposite = {}, {}
    hist, joint, ones, scores = [], [], [], []
    for g in hosts:
        assert valid(g)
        marg, two, outside = Counter(), Counter(), Counter()
        for x in range(len(g)):
            deg, a, b, lat, sat = record(g, x)
            flags = bits(a, b, lat, sat)
            for key in [('third', a), ('fourth', b), ('joint', lat, sat),
                        ('lat+fourth', lat, b)]:
                marg[deg, key] += 1
            for i, j in combinations(range(len(flags)), 2):
                two[deg, i, j, flags[i], flags[j]] += 1
            if x not in roots:
                outside[deg, a, b] += 1
            name = profile(g, x)
            support = full(g, x, books)
            assert support_names.setdefault(support, name) == name
            assert opposite.setdefault(name, support) == support
        hist.append(marg)
        joint.append(two)
        ones.append(outside)
        scores.append(sum(profile(g, x) in {target, 'p-'} for x in range(len(g))))
        print(target, len(g), [profile(g, x) for x in roots], scores[-1])
    assert hist[0] == hist[1] and ones[0] == ones[1]
    assert (joint[0] == joint[1]) == pairwise
    n = len(hosts[0])
    assert n == len(hosts[1]) == 2*scores[0] == 2*scores[1]+2
    return 2*n


if __name__ == '__main__':
    marks = test([sparse(False), sparse(True)], [True, False],
                 'NP-GS', 31, 11, False)
    marks += test([dense(i, j) for i in (0, 1) for j in (0, 1)],
                  [False, True, True, False], 'PQ-GS', 74, 14, True)
    print('marks', marks)
