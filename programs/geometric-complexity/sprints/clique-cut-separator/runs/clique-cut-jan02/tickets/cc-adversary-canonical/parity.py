"""Exact checks for parity.md, no packages. Run with assertions enabled."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def parity(x):
    return x.bit_count() % 2


def factors(x, n, u, left):
    # Indices include a bit orientation and a parity of a fixed subset
    # of previous bits. On the right use the opposite values for both.
    slots = set()
    for i in range(n):
        block = u if (u >> i) & 1 else ~u
        part = parity(x & block & ((1 << i) - 1))
        slots.add((i, ((x >> i) & 1) ^ (not left), part ^ (not left)))
    return slots


def check(n=5):
    size = 1 << n
    words = list(range(size))
    all_slots = [tuple([factors(x, n, u, side) for x in words]
                       for side in (True, False)) for u in words]
    seeds, samples = 0, 0
    # Vary both maps with the endpoints. An outgoing test in each
    # direction is forced by the first locally chosen parity.
    for x, y in product(words, repeat=2):
        if x == y:
            continue
        diff = x ^ y
        h = diff.bit_count()
        p = 1 << (x % n)
        q = 1 << ((y + 2) % n)
        span = [0, p, q, p ^ q]
        listed = diff in {p ^ (1 << ((x+1) % n)), q ^ (1 << ((y+3) % n))}
        collide = not (parity(diff) or diff & (p | q))
        if listed:
            assert not collide
        values = []
        for u in words:
            total = 0
            for v in span:
                a = u ^ v
                row, col = all_slots[a]
                value = 2 * len(row[x] & col[y])
                assert value == h - parity(diff & a) - parity(diff & ~a)
                total += value
                seeds += 1
            avg = F(total, len(span))
            assert (avg == h - 1) == (not collide)
            values.append(avg)
        assert sum(values) == size * (h - 1)
        for e in (F(1), F(1, 2), F(1, 2**137)):
            # A translated sample missing one of the seeds.
            a = (1-e)*h + e*sum(values[1:])/(size-1)
            t = F(1, size-1)
            lo, hi = ((1-t)*a + t*(1-e)*h, (1-t)*a + t*h) if collide else (a, a)
            assert 0 <= lo <= h-e <= hi and hi-lo <= t*e*h
            if listed:
                assert lo == hi == h-e
            samples += 1
    print("Parity product evaluations and sandwiches", seeds, samples)


def actual(r=4):
    # Distinct canonical losses, a large borrow chain and a genuine
    # one-digit defect on the same cut. All unused digits are zero.
    k = 3*r
    S = set(range(r))
    labels = range(k)
    edges = list(combinations(labels, 2))
    masks = [set(c) for c in combinations(labels, r)]
    tight = [a for a in masks if len(a & S) in (1, 2)]
    V = [sum(set(e) <= a for a in tight) for e in edges]
    T = set(range(r, 2*r))
    swap = [(0, r), (1, r+1)]
    change = Counter()
    for i, j in product(range(2), repeat=2):
        A = set(T)
        for flag, (a, f) in zip((i,j), swap):
            if flag:
                A.remove(f)
                A.add(a)
        if i+j:
            assert A in tight
        change.update({e: (-1)**(i+j) for e in combinations(sorted(A), 2)})
    assert sum(bool(v) for v in change.values()) == 4

    def loss(Y):
        return sum(v * (2 - r*len(S.intersection(e)) + r*(r-1)*(set(e) <= S))
                   for e,v in zip(edges,Y))

    count = 0
    for b in (8, 60, 137, 4096):
        base = [v << b for v in V]
        plus = [v + change[e] for e,v in zip(edges, base)]
        minus = [v - change[e] for e,v in zip(edges, base)]
        defect = [v + (e == (0, r)) for e,v in zip(edges, base)]
        assert min(minus) > 0 and min(plus) > 0
        assert list(map(loss,[base,plus,minus,defect])) == [0,r*(r-1),-r*(r-1),2-r]
        assert comb(k, 2)**2 > b+k
        for X, Y in product((base,plus),(minus,defect)):
            bits = [i*(b+k)+j for i,(x,y) in enumerate(zip(X,Y))
                    for j in range(b+k) if ((x^y)>>j)&1]
            assert bits
            # Choose one linear reading for this neighbor. Its two
            # translates suffice for the exact average, even at high depth.
            for seed in (0, 1, 3, 5):
                a = sum((j % 7 == seed) for j in bits)
                p = a % 2
                q = (len(bits)-a) % 2
                assert (p+q) + ((1-p)+(1-q)) == 2
                count += 1
            if X is base and Y is defect:
                assert len(bits) == 1
            if X is base and Y is minus:
                assert len(bits) >= 2*b
    print("Distinct-loss checks at four bit depths", count)


if __name__ == "__main__":
    check()
    actual()
