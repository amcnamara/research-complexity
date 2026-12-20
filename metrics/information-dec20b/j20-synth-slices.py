"""Integer controls for the section-count and shattering arguments."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def rank(rows):
    # Homogeneous lift. Fraction-free elimination, exact over the rationals.
    a = [list(x) + [1] for x in rows]
    r = 0
    for i in range(len(a[0])):
        k = next((j for j in range(r, len(a)) if a[j][i]), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        for j in range(r+1, len(a)):
            if a[j][i]:
                a[j] = [a[r][i]*x-a[j][i]*y for x, y in zip(a[j], a[r])]
        r += 1
    return r


def sections(n):
    x = list(product((-1, 1), repeat=n))
    seen = set()
    for k in range(1, n+2):
        for points in combinations(x, k):
            if rank(points) == k:
                cell = frozenset(t for t in x if rank(points+(t,)) == k)
                assert len(cell) <= 2**(k-1)
                seen.add(cell)
    return seen


def projection(x, s):
    return tuple(x[i] for i in s)


def controls(n):
    cells = sections(n)
    sizes = Counter(map(len, cells))
    for m in range(1, n+1):
        large = sum(k for s, k in sizes.items() if s >= 2**m)
        assert large*2**(m*(m-1)) <= 2**(n*(n+1))
    cube = list(product((-1, 1), repeat=n))
    rows = list(product(range(-1, 2), repeat=n))
    restricted = {}
    for a in rows:
        restricted[a] = frozenset(x for x in cube if abs(dot(a, x)) <= 1)
    checks = 0
    for cell in cells:
        if len(cell) < 2**(n//2):
            continue
        admitted = [a for a in rows if cell <= restricted[a]]
        traces = 0
        for d in range(n+1):
            for s in combinations(range(n), d):
                if len({projection(x, s) for x in cell}) < 2**d:
                    continue
                traces += 1
                complement = tuple(i for i in range(n) if i not in s)
                groups = defaultdict(list)
                for a in admitted:
                    groups[projection(a, complement)].append(projection(a, s))
                for g in groups.values():
                    assert len(g) <= 2**d * comb(2+d, d)
                    for a, b in combinations(g, 2):
                        assert sum(abs(v-w) for v, w in zip(a, b)) <= 2
                        checks += 1
        assert traces >= len(cell)
    # Small joint example. Overlap is allowed in the cover lower bound.
    sets = set(restricted.values())
    best = (0, 0, 0)
    for f, g in combinations(sets, 2):
        body = f & g
        if body:
            largest = max(len(c) for c in cells if c <= body)
            best = max(best, ((len(body)+largest-1)//largest, len(body), largest))
    return len(cells), checks, best


def exponents():
    # n=2^k. Include both endpoints in the simultaneous regime.
    count = 0
    assert 4*5**16 < 2**8*4**16
    for k in (1024, 1025, 1123, 2048, 4096):
        n = 2**k
        d = (n+15)//16
        for m in (2, 3, 17, n//(2*k), n//k):
            h = m*k//256
            cost = n*(n+1)-(n-h)*(n-h-1)
            assert cost <= 2*n*h+2*n
            twice = 2*cost+m*(8*n+4*d-k*d)
            assert 64*twice <= -m*n*k
            assert n*m*k >= 128*(m+1)
            assert 512*(h-m-1) >= m*k
            count += 1
    return count


if __name__ == "__main__":
    for n in (3, 4):
        print(n, "sections, coefficient pairs, (cover bound, size, largest):", controls(n))
    print("exponent checks:", exponents())
