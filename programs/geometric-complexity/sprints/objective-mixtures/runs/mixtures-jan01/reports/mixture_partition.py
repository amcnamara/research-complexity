"""Small integer fixtures for the grouped partition and exact hit recurrence."""
from collections import Counter, defaultdict
from itertools import product
from math import comb
from random import Random


def subsets(u):
    a = u
    while True:
        yield a
        if not a:
            return
        a = (a - 1) & u


def colour(v, a):
    s = 0
    while a:
        x = a & -a
        s ^= v[x.bit_length()-1]
        a -= x
    return s


def good(v, u, w):
    assert w & ~u == 0
    erased = {colour(v, a) for a in subsets(u ^ w)}
    hits = [v[i] for i in range(len(v)) if w >> i & 1]
    if any(z in erased for z in hits):
        return None
    if any(x ^ y in erased for i, x in enumerate(hits) for y in hits[i+1:]):
        return None
    return erased


def choose(q, m, rng, stats):
    # Exact distribution for one block. Stop a layer once all columns covered.
    cols = {w for w in range(1 << m) if w.bit_count() == q}
    by_block = []
    for _ in range(4*(m+1)*(1 << q)):
        if not cols:
            break
        u = rng.randrange(1 << m)
        if u.bit_count() < q:
            continue
        b = (2*(m+1)**2-1).bit_length()
        size = 1 << (u.bit_count()-q+b)
        v = [rng.randrange(size) if u >> i & 1 else 0 for i in range(m)]
        assigned = {}
        for w in sorted(cols):
            if w & ~u:
                continue
            d = good(v, u, w)
            stats['tested columns'] += 1
            if d is not None:
                assigned[w] = d
            else:
                stats['rejected columns'] += 1
        if assigned:
            by_block.append((v,assigned))
            cols.difference_update(assigned)
    assert not cols
    return by_block


def g(j):
    return (j-1)*(j-2)//2


def pairs(s):
    return s*(s-1)//2


def rectangles(m, rng, stats):
    table = Counter()
    complement = Counter()
    for q in range(m+1):
        for v,assigned in choose(q,m,rng,stats):
            rows = defaultdict(list)
            for a in range(1 << m):
                rows[colour(v,a)].append(a)
            for c, group in rows.items():
                # Replay both sides of this rectangle partition.
                for w, accepted in assigned.items():
                    out = table if c in accepted else complement
                    out.update((a,w) for a in group)
            stats['assigned'] += len(assigned)
            stats['shared blocks'] += len(assigned) > 1
    for a,w in product(range(1 << m), repeat=2):
        h = table[a,w]
        j = (a & w).bit_count()
        assert h + complement[a,w] == 1
        assert j > 2 or h == int(j == 0)
        stats['binary entries'] += 1
        if j >= 3:
            stats['large kept' if h else 'large dropped'] += 1
    return table


def full(tables, a, w, m):
    if m <= 1:
        return g((a & w).bit_count())
    b = m - m//2
    x,y = a >> b,w >> b
    h = tables[m//2][x,y]
    j = (x & y).bit_count()
    cut = (1 << b)-1
    s = (a & w & cut).bit_count()
    tail = full(tables, a & cut,w & cut,b)
    terms = (h*tail, g(j)-h, (j-1+h)*s, (1-h)*pairs(s))
    assert min(terms) >= 0
    return sum(terms)


def verify():
    rng = Random(8424)
    stats = Counter()
    tables = {m: rectangles(m,rng,stats) for m in range(1,10)}
    for m in range(1,10):
        for a,w in product(range(1 << m), repeat=2):
            j = (a & w).bit_count()
            v = full(tables,a,w,m)
            assert v == g(j) and v+pairs(j) == (j-1)**2
            stats['exact pairs'] += 1
    # Use all larger first-block tables, including any three-hit spill.
    for m,t in tables.items():
        for a,w in product(range(1 << m), repeat=2):
            j,h = (a&w).bit_count(), t[a,w]
            for s in range(6):
                assert g(j+s) == h*g(s) + (g(j)-h) + (j-1+h)*s + (1-h)*pairs(s)
                stats['suffix checks'] += 1
    # Explicit control. Two identical nonzero classes permit a false two-hit.
    assert good([1,1],3,3) is None and colour([1,1],3) == 0
    # A legal three-hit coincidence can depend on the outside labels.
    v = [1,2,7,4]
    d = good(v,15,7)
    assert d == {0,4} and colour(v,7) in d and colour(v,7) != 0
    assert good([1,2,4,8],15,7) == {0,8}
    assert colour([1,2,4,8],7) not in {0,8}
    # Only avoiding singleton zero classes would miss a forbidden pair.
    # Only testing for raw zero would miss some disjoint pairs.
    assert colour(v,8) != 0 and colour(v,8) in d
    for m in range(1,257):
        assert sum(comb(m,j) * 2**j for j in range(m+1)) == 3**m
        assert 2**m * 4 < 2**(2*(m+1))
        assert 2**(m//2) * 2**m <= 3**m
        b = (2*(m+1)**2-1).bit_length()
        assert 2*(m+1)**2 <= 2**b < 4*(m+1)**2
        stats['size checks'] += 1
    print(dict(stats))


if __name__ == "__main__":
    verify()
