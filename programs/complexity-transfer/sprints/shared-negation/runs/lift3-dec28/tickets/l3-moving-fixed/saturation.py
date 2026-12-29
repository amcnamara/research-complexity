"""Finite checks for the table-preserving release and the two fixed ends."""
from collections import Counter
from functools import cache
from itertools import product, combinations

# Triangle edges 0..2, contact 3, exposed boundary signal 4.
inc = ((0,2,3), (0,1), (1,2), (3,4))
masks = tuple(sum(1 << e for e in a) for a in inc)
stats = Counter()


def pack(*sets):
    return tuple(frozenset(s) for s in sets)


def sub(x,y):
    return all(a <= b for a,b in zip(x,y))


def step(w, triples=True):
    eq = [{e} for e in range(6)]
    ds = []
    for s in w:
        d = {0}
        for a,b in combinations(s,2):
            d |= {p ^ a ^ b for p in d}
        for x in d:
            coords = [e for e in range(5) if x >> e & 1]
            if len(coords) == 3:
                ds.append(coords)
            if len(coords) in (1,2):
                i,j = (coords+[5])[:2]
                eq[i].add(j)
                eq[j].add(i)
    # Normalize equivalence explicitly before using triangles.
    for k in range(6):
        for i in range(6):
            if k in eq[i]:
                eq[i] |= eq[k]
    zero = set(eq[5])
    if triples:
        for d in ds:
            for i,j,k in [d,d[1:]+d[:1],d[2:]+d[:2]]:
                if j in eq[k]:
                    zero |= eq[i]
    zero.discard(5)
    out = []
    for s,mask in zip(w,masks):
        y = set(s)
        for e in zero:
            if mask >> e & 1:
                y |= {t ^ (1 << e) for t in y}
        out.append(y)
    return pack(*out)


@cache
def H(w):
    while (nxt := step(w)) != w:
        assert sub(w,nxt)
        w = nxt
    return w


@cache
def Q(w):
    # Delete entries unsupported across any neighboring incidence.
    while True:
        y = pack(*[{a for a in s if all(any(not (a ^ b) & m & n for b in t)
                                        for t,n in zip(w,masks))}
                   for s,m in zip(w,masks)])
        if y == w:
            return w
        w = y


def label(w,s):
    return tuple(frozenset((s & x).bit_count()%2 for x in a) for a in w)


def run():
    free = pack([0,13], [0,3], [0,6], [0,8,16,24])
    tied = pack([0,13], [0,3], [0,6], [0,24])
    assert Q(free)==free and Q(tied)==tied and step(tied,False)==tied
    assert H(tied)==H(free) and sub(free,H(tied))
    for w in [free,tied]:
        rows = [a for a in range(32) if all(a&m in s for m,s in zip(masks,w))]
        assert pack(*[{a & m for a in rows} for m in masks]) == w
    # Break the equality path with actual pins. The table can now
    # use a nonzero contact slope and the signal is restricted.
    broken = pack([0,13], [0], [0,6], [0,24])
    assert H(broken)==broken
    assert all(len(s)==1 for s in label(broken,1+8+16))
    choices = [(i,a) for i,s in enumerate(free) for a in sorted(s)]
    words = {}
    for k in range(1 << len(choices)):
        w = pack(*[{a for j,(r,a) in enumerate(choices) if i==r and k >> j & 1}
                    for i in range(len(inc))])
        words[k] = w
        y = H(w)
        assert sub(w,y) and H(y)==y
        for s in range(32):
            l = label(w,s)
            if all(len(t)<=1 for t in l):
                assert l==label(y,s)
                stats['slope assignments'] += 1
        lo = Q(w)
        while (nxt := Q(H(lo))) != lo:
            assert sub(lo,nxt)
            lo = nxt
            stats['climbs'] += 1
        hi = H(lo)
        assert Q(hi)==lo and H(hi)==hi and Q(lo)==lo
        stats['intervals'] += 1
        for i in range(len(choices)):
            if k >> i & 1:
                assert sub(H(words[k^(1<<i)]), y)
                stats['steps'] += 1
    # A tie can be added at any subset of independent sites.
    for a,b in product(range(32),repeat=2):
        if a & ~b:
            continue
        snapshot = lambda m: tuple(H(tied if m>>i&1 else free) for i in range(5))
        assert snapshot(a)==snapshot(b)
        stats['nested choices'] += 1


if __name__ == '__main__':
    run()
    print(dict(stats))
