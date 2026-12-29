"""Strict arrays and costs of nondecreasing prefix traversals in delay.md."""
from collections import Counter
from itertools import accumulate

from interval import Code


def arrays(n, m, r):
    # Increasing along both coordinates. Leave room to the bottom right.
    z = [[-1]*m for _ in range(n)]

    def rec(p, q):
        if p == n:
            yield z
            return
        lower = max(z[p-1][q] if p else -1, z[p][q-1] if q else -1)+1
        for v in range(lower, r-(n-p-1)-(m-q-1)):
            z[p][q] = v
            yield from rec(p+(q == m-1), (q+1) % m)
        z[p][q] = -1

    yield from rec(0, 0)


def check(t, m, h, z, forced=None):
    n, r = 1 << t, 1 << h
    assert n == len(z) and all(len(row) == m for row in z)

    def first(x, y):
        assert 0 <= x < y < r
        return h-(x ^ y).bit_length()+1

    # Compute minimal high-bit reads and earliest prefix settlements.
    use, delay = [0]*h, [0]*t
    for p in range(n-1):
        i = t-(p ^ (p+1)).bit_length()+1
        for q in range(m):
            j = first(z[p][q], z[p+1][q])
            use[j-1] = max(use[j-1], i)
            delay[i-1] = max(delay[i-1], j)
    use = list(accumulate(use, max))
    delay = list(accumulate(delay, max))
    if forced:
        settled = [next(j for j, b in enumerate(forced.b) if b >= i)
                   for i in range(1, t+1)]
        assert all(x <= y for x, y in zip(use, forced.a))
        assert all(x <= y for x, y in zip(delay, settled))
        use = forced.a
        delay = settled

    # Read bound, multiplied by n. The settlement bound uses a factor r.
    lengths = [n >> a for a in use]
    for row in z:
        gaps = [y-x for x, y in zip(row, row[1:])]
        assert all(d >= lengths[first(x, y)-1]
                   for x, y, d in zip(row, row[1:], gaps))
    assert m*sum((l << j) for j, l in enumerate(lengths, 1)) < 2*r*(r+n)
    tight = 0
    for p in range(n-1):
        i = t-(p ^ (p+1)).bit_length()+1
        j = delay[i-1]
        bins = Counter(x >> (h-j) for x in z[p])
        jump = sum(y-x for x, y in zip(z[p], z[p+1]))
        usable = (1 << j)-1
        assert max(bins) < usable
        for x, y in zip(z[p], z[p+1]):
            assert bins[x >> (h-j)] <= y-x
        assert sum(c*c for c in bins.values()) <= jump
        assert m*m <= usable*jump
        tight += m*m == usable*jump
    assert m*sum((1 << (h+i-j)) for i, j in enumerate(delay, 1)) < 2*r*r
    reads = [next(j for j, a in enumerate(use) if a > l) for l in range(1, t)]
    assert m*sum((1 << (t+j-l)) for l, j in enumerate(reads, 1)) < (
        n*m+4*r*(r+n))
    assert sum(max(0, end-start) for start, end in zip(reads, delay)) == sum(
        max(0, a-sum(j <= l for j in delay)-1) for l, a in enumerate(use))
    b = [sum(j <= l for j in delay) for l in range(h)]
    charged = sum(max(0, a-x-1) for a, x in zip(use, b))
    assert charged == sum(sum(x < i < a for x, a in zip(b, use))
                          for i in range(1, t))
    read = sum(a-j for j, a in enumerate(use, start=1))
    late = sum(j-i for i, j in enumerate(delay, start=1))
    assert sum(a-x-1 for a, x in zip(use, b)) == read+late+(h-t)*(h-t-1)//2
    return tight


def main():
    runs = edges = tight = 0
    for t, m, h in ((1, 2, 3), (1, 3, 3), (1, 4, 3), (2, 3, 3), (2, 4, 3)):
        for z in arrays(1 << t, m, 1 << h):
            tight += check(t, m, h, z)
            runs += 1
            edges += (1 << t)-1
    print("strict arrays, sibling boundaries, sharp Cauchy charges", runs, edges, tight)
    assert tight > 0
    cells = 0
    for t in range(1, 9):
        c = Code(t, 0, (1 << t)-1)
        m = c.Q+1
        z = [[c.history(x, q, c.h) for q in range(m)] for x in range(c.n)]
        check(t, m, c.h, z, c)
        cells += c.n*m
    print("scheduled cells", cells)


if __name__ == "__main__":
    main()
