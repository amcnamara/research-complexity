"""Independent counts from boundary step types and degree deficits.

All sizes are counts. No large instance is allocated. Within a side the
permanent entries precede all flags. Both right copies are counted.
"""

from collections import Counter
from itertools import product


def types(permanent, flags):
    """Multiplicity by (permanent, first, last) in a list."""
    size = permanent + flags
    ends = {0, size-1}
    counts = Counter((i < permanent, i == 0, i == size-1) for i in ends)
    for fixed, many in [(True, permanent), (False, flags)]:
        interior = many - sum((i < permanent) == fixed for i in ends)
        if interior:
            counts[fixed, False, False] += interior
    assert sum(counts.values()) == size
    return counts


def pair(lt, rt):
    # Step of the left cut at the slot of a right port, and conversely.
    a = 2 - (lt[0] and rt[1]) - rt[2]
    b = 2 - (rt[0] and lt[1]) - lt[2]
    out = Counter()
    out[2] += (a == 2) + (b == 2)
    out[a+b] += (1 << a) + (1 << b) - 2
    return +out


def step_tables():
    def choices(end, other):
        for u, v in product((0, 1), repeat=2):
            if end[0] and other[1] and not u:
                continue
            if other[2] and v:
                continue
            yield u, v

    count = 0
    for left, right in product(product((False, True), repeat=3), repeat=2):
        x, y = list(choices(left, right)), list(choices(right, left))
        forbidden = Counter()
        forbidden[2] = sum(u < v for u, v in x+y)
        for (a, b), (c, d) in product(x, y):
            if (a > b) != (c > d):
                forbidden[(len(x)*len(y)).bit_length()-1] += 1
        assert +forbidden == pair(left, right)
        count += 1
    print("step-type pairs", count)


def link(l, r, copies, counts):
    a, b = sum(l), sum(r)
    for (p, s), (t, u) in product(types(*l).items(), types(*r).items()):
        for width, freq in pair(p, t).items():
            counts[width] += copies*s*u*freq
    return copies*(a*(b-1)+b*(a-1))


def regular(raw_vars, arities):
    assert all(1 <= r <= 4 for r in arities)
    switches = leaves = triples = 0
    for r, howmany in arities.items():
        words = (1 << r)*howmany
        z = 1 if r == 1 else 2*r-3
        switches += z*words
        triples += (z+1)*words
        leaves += (4 if r == 1 else 2*r)*words
    assert 3*triples == leaves + 2*switches
    # Count unfilled ports in two ways.
    coordinates = 2*raw_vars
    vertices = coordinates + switches + 17*leaves
    clauses = triples + 21*leaves
    deficit = 4*coordinates + 2*switches + leaves + 3*leaves
    assert deficit == 4*vertices - 3*clauses
    nvars = vertices + 5*deficit
    nclauses = clauses + 7*deficit
    assert 3*nclauses == 4*nvars
    assert nvars == 42*raw_vars + 11*switches + 37*leaves
    return nvars, nclauses


def inventory(n):
    # Each wire to a repeated flag gets its own internal cut variables.
    chain, optional = Counter(), Counter()
    counts = 2*n*n
    counts += link((2*n+1, 0), (0, 4*n), 1, chain)
    if n > 1:
        counts += link((n, 2*n), (0, 4*n), n-1, chain)
    counts += link((0, 2*n), (n, 0), 1, chain)
    other = n + link((n+1, 0), (0, n), 1, optional)
    intervals = n*(n+1)//2
    pyramid = Counter({1: n+1, 3: intervals-n})
    parts = [regular(counts, chain), regular(other, optional), regular(intervals, pyramid)]
    combined = regular(counts + other + intervals, chain + optional + pyramid)
    assert tuple(map(sum, zip(*parts))) == combined
    if n == 1:
        assert parts[0] == (198576, 264768)
    if n in (1, 2, 3):
        assert sum(chain.values()) == (70, 642, 2286)[n-1]
    if n == 2:
        assert parts[1][0] == 38106
    if n in (2, 3, 4):
        assert parts[2][0] == (3120, 7644, 14250)[n-2]
    if n >= 512:
        q = n//8
        assert 2*(q+1) <= n and 2*q+1 <= n - n//2
        assert n - 2*q - 1 >= n//2 - q
    print("n", n, "variables by component", [a for a, _ in parts],
          "N and clauses", combined)
    return combined


if __name__ == "__main__":
    step_tables()
    for n in (1, 2, 3, 4, 511, 512, 513, 519, 520, 521):
        inventory(n)
