"""Test the unrestricted Index rank formula, leaf supports and crossing test.

No proof search. The masks describe subsets of the sites of a finite triangle.
Bit (t*(t+1)//2 + x) represents site (x,t), 0 <= x <= t.
"""
from itertools import product


def bit(x, t):
    return 1 << (t*(t+1)//2 + x)


def ends(n, sites):
    positions = sites & 1
    for t in range(1, n):
        level = (sites // bit(0, t)) & ((1 << (t+1))-1)
        positions = level & (positions | (positions << 1))
    return positions


def contour(n, sites):
    """Extract a cycle from the boundary of the reachable cluster."""
    reached = set()
    boundary = set()
    for t in range(n):
        for x in range(t+1):
            y = t-x
            if not sites & bit(x, t):
                continue
            if t and (x-1, y) not in reached and (x, y-1) not in reached:
                continue
            reached.add((x, y))
            corners = [(x, y), (x+1, y), (x+1, y+1), (x, y+1)]
            for a, b in zip(corners, corners[1:]+corners[:1]):
                if (b, a) in boundary:
                    boundary.remove((b, a))
                else:
                    boundary.add((a, b))
    start, end = (0, 0), (1, 0)
    assert (start, end) in boundary
    reached_end = [v for v in reached if sum(v) == n-1]
    assert len(reached_end) == 1
    # Find a simple path back. It can visit a vertex with four incident edges.
    pred = {end: None}
    work = [end]
    while start not in pred:
        v = work.pop()
        for a, b in sorted(boundary):
            if a == v and b not in pred:
                pred[b] = v
                work.append(b)
    cycle = []
    v = start
    while v is not None:
        cycle.append(v)
        v = pred[v]
    length = len(cycle)
    assert length >= 2*(n+1)
    blocked = set()
    escape = out = 0
    for (x, y), (i, j) in zip(cycle[1:]+cycle[:1], cycle):
        # Directions follow clockwise order with y downward.
        dx, dy = i-x, j-y
        if (dx, dy) not in ((0, 1), (-1, 0)):
            continue
        out += 1
        external = (x, y) if dy else (i, j)
        if sum(external) == n:
            escape += 1
        else:
            assert not sites & bit(external[0], sum(external))
            blocked.add(external)
    assert 2*out == length and escape <= 2 and 4*(len(blocked)+1) >= length


def crosses(n, sites, j):
    """Overestimate outside paths by allowing entry anywhere from the side."""
    positions = set()
    left = 2*j <= n-1
    for t in range(1, n):
        candidates = positions | {x+1 for x in positions} | ({0} if left else {t})
        positions = {x for x in candidates if sites & bit(x, t)}
    return any((x > j if left else x < j) for x in positions)


def downset(b, support):
    result = set(support)
    for i in range(b):
        result.update([s ^ (1 << i) for s in result if s >> i & 1])
    return result


def mod_rank(columns, prime):
    basis = {}
    for column in columns:
        v = [a % prime for a in column]
        for k in range(len(v)):
            a = v[k]
            if not a:
                continue
            if k not in basis:
                inv = pow(a, -1, prime)
                basis[k] = [x*inv % prime for x in v]
                break
            v = [(x-a*y) % prime for x, y in zip(v, basis[k])]
    return len(basis)


def lifted_columns(values, b, m, forced):
    # All tables, even when a coordinate is fixed by the substitution.
    for col in product(range(2**m), repeat=b):
        yield [values[forced | sum(((t >> a) & 1) << k
                                  for k, (t, a) in enumerate(zip(col, row)))]
               for row in product(range(m), repeat=b)]


def check(n):
    b = n*(n+1)//2
    h = n-1
    size = 1 << b
    coeff = [(-1)**(b-s.bit_count()) if ends(n, s) else 0 for s in range(size)]
    assert coeff[-1] == 1
    values = coeff[:]
    for i in range(b):
        for z in range(size):
            if z >> i & 1:
                values[z] += values[z ^ (1 << i)]
    for z, value in enumerate(values):
        if not value:
            continue
        assert z & 1
        for t in range(h):
            for x in range(t+1):
                if z & bit(x, t):
                    assert z & (bit(x, t+1) | bit(x+1, t+1))
    supports = []
    for j in range(n):
        leaf = bit(j, h)
        monomials = set()
        for s in range(size):
            if s & leaf:
                continue
            c = coeff[s] + coeff[s | leaf]
            assert abs(c) == int(ends(n, s | leaf) == 1 << j)
            if c:
                assert s.bit_count() <= b-n
                contour(n, s | leaf)
                monomials.add(s)
        down = downset(b, monomials)
        assert all(not crosses(n, d, j) for d in down)
        supports.append((leaf, down))
    print("side", n, "leaf dimensions at m=4",
          [sum(3**d.bit_count() for d in down) for _, down in supports], "of", 4**b)
    for m in {2: (2, 3, 4), 3: (2,)}.get(n, ()):
        for prime in (2, 3):
            for forced, down in [(0, None), *supports]:
                predicted = m**b if down is None else sum((m-1)**d.bit_count() for d in down)
                matrix = lifted_columns(values, b, m, forced)
                assert mod_rank(matrix, prime) == predicted
        print("verified ranks with all columns at", n, m, "over F2 and F3")


if __name__ == "__main__":
    for side in range(2, 6):
        check(side)
