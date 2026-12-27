"""Routing, prefix prices and integral thresholds in gates.md."""
from itertools import combinations, product
from math import isqrt


def vectors(n):
    return product((0, 1), repeat=n)


def read(data, m, t, i):
    if i < m:
        return data[i]
    j = i-m
    return data[j if j < t else m+j-t]


def route():
    cases = 0
    for m in range(1, 7):
        for t in range(m+1):
            for data in vectors(2*m-t):
                table = tuple(read(data, m, t, i) for i in range(2*m))
                assert table[:t] == table[m:m+t]
                assert table[:m] + table[m+t:] == data
                cases += 1
    # For each pair of message buckets, choose simple distinct representatives
    # with two arbitrary check strings. Test the shorter representation.
    count = 0
    for p in range(1, 5):
        for h in range(p):
            for x, y in product(vectors(h), repeat=2):
                for t in range(h+1):
                    if x[:t] != y[:t]:
                        continue
                    for left, right in product(vectors(2), repeat=2):
                        msg = x + y[t:] + left + right
                        assert len(msg) == 2*h-t+4
                        a = x + (0,)*(p-h) + left
                        b = y + (0,)*(p-h-1) + (1,) + right
                        i = 2*h-t
                        assert a != b
                        assert a == msg[:h] + (0,)*(p-h) + msg[i:i+2]
                        assert b == msg[:t] + msg[h:i] + (0,)*(p-h-1) + (1,) + msg[i+2:]
                        count += 1
    print("prefix routes, representative pairs", cases, count)


def collisions():
    tests = 0
    for m in range(1, 5):
        tags = list(vectors(m))
        for t in range(m):
            for size in range((1 << t)*2, len(tags)+1):
                for family in combinations(tags, size):
                    counts = {}
                    for v in family:
                        counts[v[:t]] = counts.get(v[:t], 0) + 1
                    pairs = sum(x*(x-1) for x in counts.values())
                    assert 2 * (1 << t) * pairs >= size * size
                    tests += 1
    print("family and cut choices", tests)


def dimensions():
    tested = 0
    for l in (1024, 2048, 4096, 10000, 16384):
        s = 1 << l
        j = (l-1).bit_length()
        w = 1 << (3*j)
        v = l-6*j
        for n in (8*l+1, 16*l, 63*l):
            for extra in (0, s//2):
                threshold = s + extra
                u = threshold*l
                m = (3*u//(4*w))*w
                r = (u+3)//4 + threshold*(isqrt(l-1)+1)
                p = m-r
                budget = (threshold*(l-10*j)//w)*w
                # Loose count for three independently routed banks.
                lead = (budget+v-1)//v
                overhead = 3*((w+v-1)//v)*(1 << v)+128*(n+w+budget//w+1)
                assert lead+overhead <= threshold
                assert 0 < budget-2*r < p
                assert 0 < 2*m-budget < m
                assert p-2 < 2*m-budget
                tested += 1
    print("integral packing margins", tested)


if __name__ == '__main__':
    route()
    collisions()
    dimensions()
