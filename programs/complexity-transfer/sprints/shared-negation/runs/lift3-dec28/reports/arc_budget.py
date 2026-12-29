"""Finite controls for graph capacity with three simultaneous budgets."""

from itertools import combinations, product
from math import isqrt


def triangle(d):
    return d*(d-1)//2


def budget(k, e, d):
    h = min(k, d, (1+isqrt(1+8*e))//2)
    r = min(k-h, (e-triangle(h))//h) if h else 0
    assert triangle(h)+h*r <= e
    return h, r, (1 << h)*(r+1)+k-h-r


def profiles(k):
    """Check every indegree profile, including profiles with isolated gates."""
    count = 0
    for degrees in product(*(range(i+1) for i in range(k))):
        e, d = sum(degrees), max(degrees, default=0)
        h, r, _ = budget(k, e, d)
        start = 0
        spent = 0
        while spent < triangle(h):
            spent += degrees[start]
            start += 1
        assert spent <= triangle(h)+h
        suffix = sum((1 << j)-1 for j in degrees[start:])
        assert suffix <= (r+1)*(1 << h)
        # Scaled by 2^k, so every division is exact.
        unit = 1 << k
        b = unit
        total = pay = 0
        for j in range(k+1):
            n = degrees.count(j)
            nxt = (b+n*unit)//2
            assert 2*nxt == b+n*unit or j == k
            if j < k:
                assert j*b == (j+2)*n*unit-2*((j+2)*nxt-(j+1)*b)
            total += j*b
            pay += (j+2)*n*unit
            assert total <= pay+2*unit
            b = nxt
        assert pay == (e+2*k)*unit
        count += 1
    return count


def small(k):
    """Check every ordered graph and every admissible list, through four gates."""
    bits = [1 << j for j in reversed(range(k))]
    arcs = list(combinations(bits, 2))
    best = {}
    lists = steps = 0
    for graph in range(1 << len(arcs)):
        pred = {j: 0 for j in bits}
        for i, (a, b) in enumerate(arcs):
            if graph >> i & 1:
                pred[b] |= a
        d = max((m.bit_count() for m in pred.values()), default=0)
        e = graph.bit_count()
        h, _, _ = budget(k, e, d)
        cut = paid = 0
        while paid < triangle(h):
            paid += pred[bits[cut]].bit_count()
            cut += 1
        bad = [0]*(1 << k)
        for x, y in combinations(range(1 << k), 2):
            if any(x & ~y & j and not y & ~x & pred[j] for j in bits):
                bad[y] |= 1 << x
        cap = 0
        for mask in range(1, 1 << (1 << k)):
            if any(mask & (1 << y) and mask & b for y, b in enumerate(bad)):
                continue
            words = [x for x in range(1 << k) if mask >> x & 1]
            events = set()
            for x, y in zip(words, words[1:]):
                j = 1 << ((x ^ y).bit_length()-1)
                assert y & j and x & pred[j] == y & pred[j]
                assert (j, x & pred[j]) not in events
                events.add((j, x & pred[j]))
                steps += 1
            pre = len({x >> (k-cut) for x in words})
            assert len(words)-pre <= sum(1 << pred[j].bit_count() for j in bits[cut:])
            lists += 1
            cap = max(cap, len(words))
        for E in range(e, len(arcs)+1):
            for D in range(d, k+1):
                best[E, D] = max(best.get((E, D), 0), cap)
    for (e, d), size in best.items():
        _, _, construction = budget(k, e, d)
        assert construction <= size <= 2*construction
    return len(best), lists, steps


if __name__ == "__main__":
    print("profiles", sum(profiles(k) for k in range(9)))
    print("budgets, lists, steps", list(map(sum, zip(*(small(k) for k in range(5))))))
