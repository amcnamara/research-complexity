"""Test all fixed cosets at small sizes and the binary line obstruction."""
from itertools import permutations, product
from math import comb
from orbits import indices


def desc(p):
    words = {(1,)*p: 1}
    for a in product(range(2), repeat=p):
        if not any(a) or any(a[i]*a[i-1] for i in range(p)):
            continue
        w = tuple(1 if a[i] else 0 if a[i-1] else 2 for i in range(p))
        words[w] = (-1)**(sum(a)+1)
    assert (1+len(words))**2 <= 3**p
    for x in product(range(2), repeat=p):
        assert sum(v for w,v in words.items()
                   if all(a == 2 or a == b for a,b in zip(w,x))) == int(any(x))
    return len(words)


def canonical(v, p):
    r = len(v) % p
    cycles = []
    for i in range(0, len(v)-r, p):
        x = v[i:i+p]
        cycles.append(min(x[j:]+x[:j] for j in range(p)))
    return tuple(sorted(cycles)), v[len(v)-r:]


def fixed(n, p):
    seen = set()
    stable = []
    for v in permutations(range(n)):
        key = canonical(v, p)
        if key in seen:
            continue
        seen.add(key)
        for k in range(0, n-1, 2):
            u = tuple(i^1 if i in [k,k+1] else i for i in v)
            if canonical(u, p) != key:
                break
        else:
            stable.append(key)
    assert len(seen) == dict(indices(n))[p]
    assert stable == ([canonical(tuple(range(n)), p)] if p == 2 else [])


def small_span(a):
    k = a//3
    rows = {}
    def reduce(v):
        while v and v.bit_length() in rows:
            v ^= rows[v.bit_length()]
        return v
    count = 0
    for w in product(range(3), repeat=a):
        counts = [w.count(i) for i in range(3)]
        if not counts[1]:
            continue
        if max(counts) <= a-k:
            size = comb(a, counts[0])*comb(a-counts[0],counts[1])
            assert size >= comb(a,k)
            continue
        count += 1
        b = sum(1 << i for i in range(a) if w[i] == 1)
        v = 1 << b
        for i in range(a):
            if w[i] == 2:
                v |= v << (1 << i)
        v = reduce(v)
        if v:
            rows[v.bit_length()] = v
    hit = (1 << (1 << a))-2
    assert reduce(hit)
    print('width, thin masks, rank before and with hit', a, count, len(rows), len(rows)+1)


if __name__ == '__main__':
    for n in range(2, 9):
        for p, _ in indices(n):
            fixed(n,p)
    for p in (3,5,7,11):
        print('cycle and signed length', p, desc(p))
    for a in range(3, 12):
        small_span(a)
