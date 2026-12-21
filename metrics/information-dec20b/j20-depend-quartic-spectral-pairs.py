"""Replay paired-slot reductions and the finite power budget. No random tensor sampling."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from random import Random


def matchings(vertices, group):
    if not vertices:
        yield ()
        return
    x = vertices[0]
    yield from matchings(vertices[1:], group)
    for idx, y in enumerate(vertices[1:], 1):
        if group[x] == group[y]:
            continue
        for rest in matchings(vertices[1:idx]+vertices[idx+1:], group):
            yield ((x, y),) + rest


def flipsets(vs):
    for k in range(len(vs)+1):
        yield from combinations(vs, k)


class Parts:
    def __init__(self, size):
        self.p = list(range(size))

    def find(self, x):
        while self.p[x] != x:
            x = self.p[x]
        return x

    def link(self, x, y):
        self.p[self.find(x)] = self.find(y)

    def count(self, vs):
        return len({self.find(v) for v in vs})


def check(k, r, edges, pairs, planted, counts, *, good=True):
    size = k*r
    removed = set(planted)
    groups, slots, live = Parts(size), Parts(4*size), Parts(size)
    ext = set(range(4*size))
    for i, j in pairs:
        assert i//k != j//k
        groups.link(i, j)
        removed.update((i, j))
        for t in range(4):
            slots.link(4*i+t, 4*j+t)
    for i, j in edges:
        ext.remove(i)
        ext.remove(j)
        slots.link(i, j)
        if i//4 in removed and j//4 in removed:
            groups.link(i//4, j//4)
    h = defaultdict(list)
    ends = Counter(slots.find(i) for i in ext)
    ends.update(slots.find(4*i+t) for i in planted for t in range(4))
    touches = set()
    for i in range(4*size):
        if i//4 in removed:
            touches.add(slots.find(i))
        else:
            h[slots.find(i)].append(i//4)
    f = lost = free = e = b = 0
    for j in {slots.find(i) for i in range(4*size)}:
        n = len(h[j])
        assert n + ends[j] in (0, 2)
        if not n:
            f += 1
            lost += ends[j]//2
        else:
            b += int(j in touches)
            if n == 2:
                live.link(*h[j])
                e += 1
            else:
                free += 1
    a = groups.count(removed)
    remaining = sorted(set(range(size))-removed)
    c = live.count(remaining)
    j = len(remaining)
    d = e-j+c
    q = len(planted)
    exponent = f-3*(len(pairs)+q)
    assert free == len(ext) + 4*q-2*lost
    assert exponent <= a-b <= 1-c
    counts["tested"] += 1
    if not j:
        counts["constant"] += 1
        return
    assert d >= 0 and a <= b
    second = 2*exponent+c-d
    assert second <= 1
    if second <= 0:
        counts["small"] += 1
        return
    assert a == b and exponent == 0 and c == 1 and d == 0
    if lost:
        counts["lost"] += 1
        counts["planted loss"] += (q > 0)
        return
    assert q == 0
    counts["promoted"] += 1
    if pairs:
        counts["trimmed"] += 1
    if good:
        assert a <= r-1 and j >= k+r-1
    return j


def make(k, r, star=False, bad=False):
    # Every slot is numbered, so the endpoints of a contraction are unambiguous.
    tree = [(4*i+1, 4*i+4) for i in range(k-1)]
    anchors = (0, 4*k-3)
    if star:
        assert k == 4
        tree = [(0, 4), (1, 8), (2, 12)]
        anchors = (5, 9)
    if bad:
        anchors = (0, 2)
    zslots = set(range(4*k))-set(anchors)
    for i, j in tree:
        zslots.difference_update((i, j))
    vs = list(range(k*r))
    edges = [(i+4*k*a, j+4*k*a) for i, j in tree for a in range(r)]
    zs = sorted(i+4*k*a for i in zslots for a in range(r))
    return vs, edges, zs


def replay():
    counts = Counter()
    for k, r in [(1, 2), (1, 3), (2, 2)]:
        vs, edges, zs = make(k, r)
        for links in matchings(zs, {i: i//(4*k) for i in zs}):
            partition = Parts(r)
            for i, j in links:
                partition.link(i//(4*k), j//(4*k))
            if partition.count(range(r)) > 1:
                continue
            for pairs in matchings(vs, {v: v//k for v in vs}):
                left = sorted(set(vs)-{x for p in pairs for x in p})
                for q in flipsets(left):
                    check(k, r, edges + list(links), pairs, q, counts)
    rng = Random(7712)

    def choose(items, skip):
        items = list(items)
        rng.shuffle(items)
        pairs = []
        while items:
            x = items.pop()
            options = [i for i in items if i//skip != x//skip]
            if options and rng.randrange(10):
                y = rng.choice(options)
                items.remove(y)
                pairs.append((x, y))
        return pairs, set(items)

    trials = 0
    while trials < 6000:
        k, r = rng.randint(2, 8), rng.randint(2, 5)
        vs, edges, zs = make(k, r, star=(k == 4))
        links, _ = choose(zs, 4*k)
        partition = Parts(r)
        for i, j in links:
            partition.link(i//(4*k), j//(4*k))
        if partition.count(range(r)) != 1:
            continue
        pairs, _ = choose(vs, k)
        q = [v for v in sorted(set(vs)-{i for p in pairs for i in p})
             if rng.randrange(5) == 0]
        check(k, r, edges+links, pairs, q, counts)
        trials += 1

    # Same-position pairings including all free slots on the removed vertices.
    for k, removed, bad in [(4, [3], False), (3, [1, 2], True)]:
        _, edges, zs = make(k, 2, star=(k == 4), bad=bad)
        links = [(v, v+4*k) for v in zs if v//4 in removed]
        pairs = [(v, v+k) for v in removed]
        j = check(k, 2, edges+links, pairs, [], counts if not bad else Counter(),
                  good=not bad)
        assert j == (2 if bad else 6)
    assert counts["trimmed"] and counts["planted loss"]
    print(dict(counts), "misplaced anchors 3 -> 2")


def powers():
    delta = F(1, 20**20)
    width = 32-8*delta
    assert width/2 == 16-4*delta
    assert F(15, 16)-(1-2/width) == delta/(16*(4-delta))
    cases = 0
    for k in range(1, 16):
        loss = 20**(k-1)*delta
        assert 21*(2-loss) > width
        for r in range(2, 21):
            assert 34-r*loss > width
            assert r*loss+300*delta < 1
            if k < 15:
                assert r*loss <= 20**k*delta
            cases += 1
    print("power comparisons", cases)


if __name__ == "__main__":
    replay()
    powers()
