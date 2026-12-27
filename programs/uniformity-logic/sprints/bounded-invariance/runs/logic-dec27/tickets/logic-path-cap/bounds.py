"""Finite checks of both uniform translations, conditional on the band formula."""
from itertools import combinations, permutations, product
from math import isqrt
from bands import band


def aligned(left, right):
    """Reach the last member of left by positive simultaneous succession."""
    left, right = tuple(left), tuple(right)
    if not left:
        return True
    if not right:
        return False
    a = dict(zip(left, left[1:]))
    b = dict(zip(right, right[1:]))
    reach = {(left[0], right[0])}
    while True:
        new = reach | {(a[u], b[v]) for u, v in reach if u in a and v in b}
        if new == reach:
            return any(u == left[-1] for u, _ in reach)
        reach = new


def degree(order, edges):
    if not order or any((i, i) in edges or (j, i) not in edges for i, j in edges):
        return False
    for v in order:
        neighbors = [w for w in order if (v, w) in edges]
        if not aligned(product(neighbors, repeat=2), order):
            return False
    return True


def marks(order):
    """Close truncated addition, then rank 0 and twice a marked rank plus 1."""
    if not order:
        return []
    first = order[0]
    succ = dict(zip(order, order[1:]))
    add = {(x, first, x) for x in order}
    while True:
        new = add | {(x, succ[y], succ[z]) for x, y, z in add if y in succ and z in succ}
        if new == add:
            break
        add = new
    fixed = {first}
    while True:
        new = fixed | {succ[z] for x, y, z in add if x == y and x in fixed and z in succ}
        if fixed == new:
            return [u for u in order if u in fixed]
        fixed = new


def signs(order, points, mask):
    yes = [x for x in order if mask >> x & 1]
    no = [x for x in order if not (mask >> x & 1)]
    return aligned(points, yes) and aligned(points, no)


def reverse():
    assert not degree((), set())
    assert not degree((1,), {(1, 1)})
    assert not degree((1, 2), {(2, 1)})
    graphs = degree_rows = sign_rows = 0
    for n in range(1, 6):
        pairs = list(combinations(range(n), 2))
        for bits in range(1 << len(pairs)):
            edges = set()
            for i, (x, y) in enumerate(pairs):
                if bits >> i & 1:
                    edges.update([(x, y), (y, x)])
            delta = max(sum((x, y) in edges for y in range(n)) for x in range(n))
            graphs += 1
            for order in permutations(range(n)):
                assert degree(order, edges) == (delta <= isqrt(n))
                degree_rows += 1
    # Each possible sign set tests the same membership predicate in both orders.
    for n in range(1, 7):
        values = [set() for _ in range(1 << n)]
        for order in permutations(range(n)):
            points = marks(order)
            for mask, answers in enumerate(values):
                yes = signs(order, points, mask)
                b = mask.bit_count()
                assert yes == (n.bit_length() <= min(b, n-b))
                answers.add(yes and bool(mask >> order[0] & 1))
                sign_rows += 1
        assert all((len(ans) == 2) == (n.bit_length() <= min(i.bit_count(), n-i.bit_count()))
                   for i, ans in enumerate(values))
    # Test both guards together at square and power boundaries. The path
    # has degree two. A 3-star with isolates crosses its cutoff at nine.
    probes = 0
    for n in range(4, 18):
        domain = list(range(n))
        for order in (domain, domain[::-1]):
            points = marks(order)
            assert points == [order[(1 << i)-1] for i in range(n.bit_length())]
        for delta in (2, 3):
            undirected = ([(x, x+1) for x in range(n-1)] if delta == 2
                          else [(0, x) for x in range(1, 4)])
            e = {(x, y) for i, j in undirected for x, y in ((i, j), (j, i))}
            orders = [domain[k:]+domain[:k] for k in domain]
            tests = [(o, degree(o, e), marks(o)) for o in orders]
            for b in range(n+1):
                answers = {ok and signs(o, d, (1 << b)-1) and o[0] < b for o, ok, d in tests}
                assert (len(answers) == 2) == (delta**2 <= n and min(b, n-b) >= n.bit_length())
                probes += 1
    print("graphs, order-degree rows, order-sign rows, joint probes",
          graphs, degree_rows, sign_rows, probes)


def rounded(d, p):
    assert p >= 1
    side = 2
    while side < p+1:
        side *= 2
    size = (2**d*side**2-1)**2
    assert side//2 < p+1 <= side
    assert size < 2**(2*d+4)*(p+1)**4
    return size


def query(d, u, times):
    a = 1
    while band(d+2*a)[0] <= u:
        if any(delay < 2**a for delay in times):
            return True
        a += 1
    return False


def forward():
    edges = queries = corrections = misses = 0
    for d in (3, 7, 8, 19):
        assert not query(d, 0, [0])
        for a in range(1, 65):
            t = 2**a
            lo, hi = band(d+2*a)
            assert rounded(d, t-1) == lo
            assert rounded(d, t) == band(d+2*a+2)[0]
            assert not query(d, lo-1, [t-1])
            for u in (lo, lo+1, hi, hi+1, band(d+2*a+2)[0]-1):
                assert query(d, u, [t-1]) and not query(d, u, [t])
            edges += 1
    d = 7
    for mask in range(1 << 10):
        hits = [j for j in range(1, 11) if mask >> (j-1) & 1]
        times = [(j+2)**2 for j in hits]
        for horizon in range(11):
            query_yes = False
            if horizon:
                u = rounded(d, (horizon+2)**2)
                query_yes = query(d, u, times)
                if hits and hits[0] == horizon:
                    misses += not query(d, u-1, times)
            found = False
            if query_yes:
                assert hits
                for j in range(1, horizon+1):
                    assert j <= hits[0]
                    if j in hits:
                        found = True
                        break
                corrections += not found
            assert found == any(j <= horizon for j in hits)
            queries += 1
    assert corrections and misses
    print("grid boundary groups, queries, corrected overshoots, one-point misses",
          edges, queries, corrections, misses)


if __name__ == "__main__":
    forward()
    reverse()
