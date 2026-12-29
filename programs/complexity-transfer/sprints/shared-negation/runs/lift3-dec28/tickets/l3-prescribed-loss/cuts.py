"""Check interval packs against exact common-cut costs and two families."""

from functools import lru_cache
from itertools import combinations
from math import log2, prod

from packing import matchings, packing


def partition(k, pairs):
    """Product form of the interval clique recurrence of Gijswijt et al."""
    @lru_cache(None)
    def cost(a, b):
        inside = [(i, j) for i, j in pairs if a <= i < j < b]
        if not inside:
            return 1
        values = []
        for p in range(a+1, b):
            cross = sum(i < p <= j for i, j in inside)
            if cross:
                values.append((1+cross)*cost(a, p)*cost(p, b))
        return min(values)
    return cost(0, k)


def direct_partition(pairs, parts=()):
    """All set partitions, pruning a group only if it has no common cut."""
    if not pairs:
        return prod(1+len(group) for group in parts)
    x, tail = pairs[0], pairs[1:]
    best = direct_partition(tail, parts+((x,),))
    for t, group in enumerate(parts):
        g = group+(x,)
        if max(i for i, j in g) < min(j for i, j in g):
            best = min(best, direct_partition(tail, parts[:t]+(g,)+parts[t+1:]))
    return best


def direct_pack(k, pairs):
    best = 1
    for mask in range(1 << (k-1)):
        cuts = [0]+[i for i in range(1, k) if (mask >> (i-1)) & 1]+[k]
        best = max(best, prod(1+sum(a <= i < j < b for i, j in pairs)
                              for a, b in zip(cuts, cuts[1:])))
    return best


def balance(k, pairs):
    """Apply the first prefix past half the logarithmic budget at each node."""
    if not pairs:
        return []
    pressure = packing(k, pairs)[1]
    j = next(p for p, v in enumerate(pressure) if v*v > pressure[-1])-1
    assert j in {q for p, q in pairs}
    left = tuple((p, q) for p, q in pairs if q < j)
    right = tuple((p-j, q-j) for p, q in pairs if j <= p)
    assert packing(j, left)[1][-1]**2 <= pressure[-1]
    assert packing(k-j, right)[1][-1]**2 < pressure[-1]
    n = len(pairs)-len(left)-len(right)
    assert n > 0
    return [n] + balance(j, left) + balance(k-j, right)


def finite():
    n = 0
    excess = (1, 1)
    for r in range(1, 6):
        for pairs in matchings(tuple(range(2*r))):
            f = packing(2*r, pairs)[1][-1]
            j = partition(2*r, pairs)
            assert f == direct_pack(2*r, pairs)
            assert j == direct_partition(pairs)
            assert f <= j <= prod(1+t for t in balance(2*r, pairs))
            if j*excess[0] > f*excess[1]:
                excess = (f, j)
            n += 1
    print("matchings, largest observed ratio of products (denom, numer)", n, excess)


def spans(n):
    """Each cell has all starts followed by all ends."""
    starts = [[] for _ in range(n)]
    ends = [[] for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            for _ in range(1 << max(0, j-i-1)):
                e = []
                starts[i].append(e)
                ends[j].append(e)
    for site, edge in enumerate(e for u, v in zip(starts, ends) for e in u+v):
        edge.append(site)
    return tuple(tuple(e) for group in starts for e in group)


def tree(h, pos=0):
    z = (1 << (1 << h))-1
    r = [(pos+i, None) for i in range(z)]
    pos += z
    inside = []
    if h:
        for _ in range(2):
            sub, pos = tree(h-1, pos)
            inside.extend(sub)
    return tuple([(x, pos+i) for i, (x, _) in enumerate(r)] + inside), pos+z


def tree_prices(h):
    n, j, total = 0, 1, 0
    previous = 1
    for t in range(h+1):
        size = (1 << (1 << t))-1
        n, total = 2*n+size, total+size
        f = max(previous**2, 1+n)
        previous = f
        assert f == (2 if t == 0 else 6**(1 << (t-1)))
        this = (1+total)*j
        j *= this
    return n, f, this


def span_prices(n):
    j = [1]
    for t in range(1, n+1):
        choices = []
        for a in range(t):
            b = t-a-1
            factor = (1 << t) - (1 << a) - (1 << b) + 2
            assert (1 << (t-1)) <= factor <= (1 << t)
            choices.append(factor*j[a]*j[b])
        j.append(min(choices))
    return j[-1]


def examples():
    for n in range(1, 8):
        p = spans(n)
        assert len(p) == (1 << n)-1
        assert packing(2*len(p), p)[1][-1] == 1 << n
        if n <= 5:
            assert partition(2*len(p), p) == span_prices(n)
    for h in range(4):
        p, k = tree(h)
        count, f, j = tree_prices(h)
        assert count == len(p) == k//2 and f == packing(k, p)[1][-1]
        if h <= 2:
            assert partition(k, p) == j
    for h in (1, 2, 3, 4, 5, 6, 7, 8):
        n = 1 << h
        _, f, j = tree_prices(h)
        print("log cells, nested F/n, nested J/n, all spans J/n",
              h, round(log2(f)/n, 4), round(log2(j)/n, 4),
              round(log2(span_prices(n))/n, 4))


if __name__ == "__main__":
    finite()
    examples()
