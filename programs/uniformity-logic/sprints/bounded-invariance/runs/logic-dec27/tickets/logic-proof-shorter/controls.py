"""Finite tests of projection, row and Ramsey arguments. No general sentence input."""
from collections import defaultdict
from functools import reduce
from itertools import combinations, product
from math import isqrt
from operator import or_


def pairs(points):
    return combinations(points, 2)


def two_columns(graph, roots):
    # The first letter means "flag", the second means "sees flag".
    # Closed bits are determined by the sign alone.
    cells = defaultdict(list)
    for x in graph:
        letters = {i: (x == i, i in graph[x]) for i in roots}
        for i, j in product(roots, repeat=2):
            cells[i, j, letters[i], letters[j]].append(x)
    return dict(cells)


def overlap():
    # The two sets of neighbors of the positive roots meet only at v.
    g = {x: set() for x in "ijabvpqrs"}
    for x, y in [*(("i", x) for x in "vpq"), *(("j", x) for x in "vrs"), *pairs("vpq")]:
        g[x].add(y)
        g[y].add(x)

    def letter(x, i):
        return (x == i, i in g[x],
                any(y in g[x] for y in g[i] - {x}),
                any(y not in g[x] for y in g[i] - {x}))

    columns = [{x for x in g if letter(x, i) == letter("v", i)} for i in "ijab"]
    assert all(len(c) >= 2 for c in columns)
    assert columns[0] & columns[1] == {"v"}
    # Attach two different v's with an edge of the proposed color.
    assert letter("v", "i") == (False, True, True, False)
    assert letter("v", "j") == (False, True, False, True)
    assert not any(all(letter("v", i)[2 if edge else 3] for i in "ij") for edge in (0, 1))
    print("v multiplicities", [len(c) for c in columns], "common legal bits for two copies", 0)


def parity():
    m = 4
    roots = tuple(range(2*m))
    words = list(product((0, 1), repeat=m))
    g = {x: set() for x in roots}
    for w in words:
        if sum(w) % 2 == 0:
            g[w] = {i for i, b in enumerate(w) if b}
            for i in g[w]:
                g[i].add(w)
    cells = two_columns(g, roots)
    for w in words:
        letters = [(False, b) for b in w + (0,)*m]
        for i, j in product(roots, repeat=2):
            assert len(cells[i, j, letters[i], letters[j]]) >= 2
        # A hypothetical point of that word can be attached to each root
        # to realize its two neighbor predicates, without changing any designated sign.
        for i in roots:
            b = letters[i][1]
            assert not b or g[i]
        if sum(w) % 2:
            assert not any(all((i in g[x]) == letters[i][1] for i in roots) for x in g)
    print("unrealized unflagged words with doubled projections", sum(sum(w) % 2 for w in words))


def homogeneous(m=7):
    # Positive and negative roots are (i,1), (i,0). Pair points are
    # (i,j,2), and two padding points have no incident edges.
    positions = range(m)
    roots = list(product(positions, (0, 1)))
    aux = {(i, j, 2) for i, j in pairs(positions)}
    g = {x: set() for x in [*roots, *aux, "p", "q"]}

    def edge(x, y):
        g[x].add(y)
        g[y].add(x)

    for x in aux:
        for i in x[:2]:
            edge(x, (i, 1))
    for x, y in pairs(aux):
        a, b, _ = x
        c, d, _ = y
        if a < c < b < d or c < a < d < b:
            edge(x, y)

    assert all(bool(g[x]) == x[1] for x in roots)
    cells = two_columns(g, roots)
    slots = {t: xs[0] for t, xs in cells.items() if len(xs) == 1}
    assert set(slots.values()) == set(roots) | aux
    assert set(x for (i, j, _, _), x in slots.items() if i == j) == set(roots)

    # Tables indexed by relative order type. Include empty cells, whose
    # identifying slots and all dependent entries are undefined.
    rules = {}

    def require(kind, args, letters, answer):
        order = sorted({p for p, _ in args})
        key = kind, tuple((order.index(p), sign) for p, sign in args), letters
        assert rules.setdefault(key, answer) == answer

    letters = list(product((0, 1), repeat=2))
    for i, j, a, b in product(roots, roots, letters, letters):
        require("count", (i, j), (a, b), min(2, len(cells.get((i, j, a, b), ()))))
    for (i, j, a, b), x in slots.items():
        for r in roots:
            require("letter", (i, j, r), (a, b), (x == r, r in g[x]))
        for (s, t, c, d), y in slots.items():
            require("pair", (i, j, s, t), (a, b, c, d), (x == y, y in g[x]))
    assert (1, 3, 2) in g[0, 2, 2] and (2, 3, 2) not in g[0, 1, 2]

    kept = 0
    for k in range(1, m+1):
        for indices in combinations(positions, k):
            sub = set(product(indices, (0, 1)))
            projected = two_columns(g, sub)
            assert projected == {t: xs for t, xs in cells.items() if t[0] in sub and t[1] in sub}
            exceptional = {xs[0] for xs in projected.values() if len(xs) == 1}
            assert exceptional == sub | {(i, j, 2) for i, j in pairs(indices)}
            assert len(exceptional) == 2*k + k*(k-1)//2
            kept += 1
    print(len(slots), "slot names for", len(set(slots.values())), "points,",
          len(rules), "rule entries,", kept, "restrictions")

def unions(columns):
    masks = {0}
    for choices in columns:
        masks = {old | new for old in masks for new in choices if new is not None}
    return masks


def rows():
    checked = 0
    choices = list(product((None, 0, 1, 2, 3), repeat=2))
    for k in range(4):
        for cols in product(choices, repeat=k):
            for pin in [None, *product(range(k), (0, 1))]:
                allowed = [c if pin is None or pin[0] != i else (c[pin[1]],)
                           for i, c in enumerate(cols)]
                brute = set()
                for bits in product((0, 1), repeat=k):
                    if pin is not None and bits[pin[0]] != pin[1]:
                        continue
                    actual = [c[b] for c, b in zip(cols, bits)]
                    if None not in actual:
                        brute.add(reduce(or_, actual, 0))
                assert unions(allowed) == brute
                checked += 1
    assert unions([(1, 2)]) == {1, 2}
    assert 3 not in unions([(1, 2)]) and 3 in unions([(1, 2), (1, 2)])
    assert unions([(None, None)]) == set()
    assert unions([]) == {0}
    print(checked, "row tables including prescribed bits")


def sizes():
    # At a root, the neighbors and distinct nonneighbors must each
    # form a singleton. Tabulate all labeled graphs at very small sizes.
    counts = []
    for n in range(1, 7):
        edges = list(pairs(range(n)))
        good = 0
        for mask in range(1 << len(edges)):
            degree = [0]*n
            for j, (a, b) in enumerate(edges):
                if mask >> j & 1:
                    degree[a] += 1
                    degree[b] += 1
            true = sum(d == 1 == n-1-d for d in degree)
            good += 0 < true < n
        counts.append(good)
    assert counts == [0, 0, 6, 0, 0, 0]
    print("graphs with both signs for the two singleton tests at sizes 1..6", counts)


def budgets():
    # Logs only. Bound the number of potential summary addresses allowing
    # the smallest d_e at every index, and check both stage inequalities.
    count = 0
    for d in (3, 4, 7, 19, 64, 1000, 65537):
        for n in (1024, 2025, 8192):
            logp = d*(2*n+1)**2
            r = (1+isqrt(d-1))*(2*n+1)
            total, e = 0, 1
            while 4**e <= logp:
                total += isqrt(logp // (4**e+3))
                e += 1
            assert total <= r < 3*n*(n+1)//2
            assert r + n.bit_length() + logp < 2**n
            assert (4*n+2+2**(2*n)).bit_length() <= logp
            count += 1
    print(count, "oracle budget comparisons")


def windows():
    # Only the arithmetic interface to the window theorem. The oracle
    # below supplies its stated comparison bit, not a formula evaluation.
    trials = 0
    for h in (1, 2, 3):
        for index in (1, 2, 5):
            a = (1 << index)*(2*h+1)
            k = 9 + 7*a
            start = 3*(1 << (k-2))-1
            last = start+(1 << a)-1
            assert last.bit_length() == start.bit_length() == k
            for mask in range(1 << (1 << h)):
                words = [i for i in range(1 << h) if mask >> i & 1]
                extended = [w << (a-h) for w in words]
                calls = 0

                def response(n):
                    nonlocal calls
                    calls += 1
                    assert start <= n <= last
                    return any(v <= n-start for v in extended)

                result = None
                if response(last):
                    lo, hi = 0, (1 << h)-1
                    while lo < hi:
                        mid = (lo+hi)//2
                        if response(start+(mid << (a-h))):
                            hi = mid
                        else:
                            lo = mid+1
                    result = lo
                assert calls <= h+1 and result == min(words, default=None)
                trials += 1
    print(trials, "padded last-offset and first-word searches")


if __name__ == "__main__":
    overlap()
    parity()
    homogeneous()
    rows()
    sizes()
    budgets()
    windows()
