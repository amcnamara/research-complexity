"""Finite adverse cases for the paired Index proof. Python 3.12+, no packages."""
from itertools import combinations, product
from math import prod


def mask(xs):
    return sum(1 << x for x in xs)


def compression():
    # Two blocks, two pair indices per block. A bit of a domain encodes
    # an entire orientation table. Test every domain and every pair tuple.
    ys = range(16)
    universe = (1 << 16) - 1
    high = [mask(y for y in ys if y >> i & 1) for i in range(4)]
    tests = []
    for a, b in product(range(2), (2, 3)):
        patterns = [i << a | j << b for i, j in product(range(2), repeat=2)]
        selected = (1 << a) | (1 << b)
        exact = [mask(y for y in ys if y & selected == p) for p in patterns]
        positive = [mask(y for y in ys if y & p == p) for p in patterns]
        tests.append((exact, positive))
    changed = strict = 0
    for domain in range(1 << 16):
        old = domain
        for i, hi in enumerate(high):
            jump = 1 << i
            up, low = old & hi, old & (universe ^ hi)
            down = low | (up >> jump) | (up & (low << jump))
            assert down.bit_count() == old.bit_count()
            for j in range(i+1):
                assert not (((down & high[j]) >> (1 << j)) & ~down)
            for exact, _ in tests:
                before = sum(bool(old & c) for c in exact)
                after = sum(bool(down & c) for c in exact)
                assert after <= before
                strict += after < before
            old = down
        changed += domain != old
        for exact, positive in tests:
            # Enough replacement signs for every permissible fiber size,
            # with exclusion now determined solely by its positive cells.
            room = sum(not (domain & c) for c in exact)
            allowed = [j for j, c in enumerate(exact) if not old & c]
            assert len(allowed) >= room
            assert all(not old & positive[j] for j in allowed)
    print('compression domains, changed, strict projection drops:', 1 << 16, changed, strict)


def planting():
    # At the actual smallest M in the terminal lemma.  Relative weights
    # of all histories of the observed block, in units of 1/(32*4^16).
    m = 16
    weights = [3 ** (m - w.bit_count()) for w in range(1 << m)]
    total = 0
    for q, base in enumerate(weights):
        # Each negative symbol plants nothing, every positive plants one.
        positive = [base + weights[q ^ (1 << j)] if q & (1 << j) else 0
                    for j in range(m)]
        denom = m + 4 * q.bit_count()
        assert m * base + sum(positive) == base * denom
        assert all(v == 0 or v == 4 * base for v in positive)
        assert all(4 * v <= base * denom for v in positive)
        total += base * denom
    assert total == 2 * m * (4 ** m)
    print('posterior blocks, ambient weight:', len(weights), total)


def witnesses():
    # A family with some forced agreements and some nearly disjoint pairs.
    # Only two pair indices per block are used by these rows.
    rows = [mask(2*i + j for i, j in enumerate(x))
            for x in product(range(2), repeat=4) if sum(x) <= 1 or x[0] == x[1] == 1]
    good = bad = repeated = varying = 0
    for k in (2, 3, 4):
        for q in range(256):
            possible = [x for x in rows if x & q == x]
            failed = [x for x in possible
                      if all((x & y).bit_count() >= k for y in possible)]
            # Even if all other Q cells are absent, this restricted family
            # has posterior mass at most the agreement bound.
            denom = prod(16 + 4 * ((q >> (2*i)) & 3).bit_count() for i in range(4))
            assert len(failed) * (4**4) * (3**k) <= denom
        for w in range(256):
            demands = []
            choices = []
            for x in rows:
                q = w | x
                opts = [y for y in rows if y & q == y and (x & y).bit_count() < k]
                if not opts:
                    bad += 1
                    continue
                good += 1
                choices.append(set(opts))
                t = opts[0] & ~w
                assert t & x == t and t.bit_count() < k
                assert opts[0] & (w | t) == opts[0]
                demands.append(t)
            repeated += len(set(demands)) < len(demands)
            varying += bool(choices) and not set.intersection(*choices)
            # For every subset the demand frequency never exceeds the
            # corresponding frequency of the planted pair addresses.
            if 2 * len(demands) >= len(rows):
                for i in range(256):
                    assert sum(i & t == i for t in demands) <= sum(i & x == i for x in rows)
    assert min(good, bad, repeated, varying) > 0
    print('witnesses, failures, repeated demand lists, no common witness:', good, bad,
          repeated, varying)


def terminal_order():
    # B has a completely zero block somewhere. Every target is attained
    # with unrestricted signs. Each fixed row misses its complemented signs.
    n, m = 4, 2
    tables = [y for y in range(1 << (n*m))
              if any(((y >> (i*m)) & 3) == 0 for i in range(n))]
    assert len(tables) == 4**n - 3**n
    seen = set()
    for address in product(range(m), repeat=n):
        readings = {sum(((y >> (i*m+j)) & 1) << i for i, j in enumerate(address))
                    for y in tables}
        assert (1 << n) - 1 not in readings
        for signs in range(1 << n):
            reach = {signs ^ z for z in readings}
            assert signs ^ ((1 << n) - 1) not in reach
            seen.update(reach)
    assert len(seen) == 1 << n
    print('dense domain, attained words, simultaneous rows:', len(tables), len(seen), 0)


def short_certificates():
    # The six edge bits of K4, odd charge at zero. All wrong stars are
    # three-bit certificates. Test closure under arbitrary binary covers.
    edges = list(combinations(range(4), 2))
    stars = [mask(i for i, e in enumerate(edges) if v in e) for v in range(4)]
    words = range(64)
    bad = [mask(x for x in words if (x & s).bit_count() % 2 != (v == 0))
           for v, s in enumerate(stars)]
    assert all(any(b >> x & 1 for b in bad) for x in words)

    def cube(s, a):
        return mask(x for x in words if x & s == a)

    cubes = [cube(s, a) for s in words if s.bit_count() <= 3 for a in words if a & s == a]
    leaves = {c for c in cubes if any(c & b == c for b in bad)}
    for c in cubes:
        if c not in leaves:
            assert all(c & (u | v) != c for u in leaves for v in leaves)
    assert cube(0, 0) not in leaves

    # Query the four cross edges of the cut 01 | 23.  For each of the
    # sixteen words two star cubes already cover all its extensions.
    cut = stars[0] ^ stars[1]
    assert cut.bit_count() == 4
    for a in words:
        if a & cut == a:
            c = cube(cut, a)
            assert any(c & (u | v) == c for u in leaves for v in leaves)
    print('width-at-most-three cubes, valid leaves, minimum width:', len(cubes), len(leaves), 4)


def covers():
    def rect(x, y):
        return mask(3*i+j for i, j in product(range(3), repeat=2) if x >> i & y >> j & 1)

    subsets = range(8)
    rectangles = [(a, b, rect(a, b)) for a, b in product(subsets, repeat=2)]
    count = 0
    for a, b, r in rectangles:
        if not r:
            continue
        for x, y, u in rectangles:
            for s, t, v in rectangles:
                if r & (u | v) != r:
                    continue
                count += 1
                if 2*(a & x).bit_count() < a.bit_count():
                    h, j, child = a & ~x, b, v
                elif 2*(b & y).bit_count() < b.bit_count():
                    h, j, child = a, b & ~y, v
                else:
                    h, j, child = a & x, b & y, u
                assert rect(h, j) & child == rect(h, j)
                assert 2*h.bit_count() >= a.bit_count() and 2*j.bit_count() >= b.bit_count()
    print('ordered binary covers including enlargement:', count)


def diamonds(levels=20):
    # The task returns z_0. Each signed address is encoded as 2*j + b.
    # A graph with a shared continuation and two auxiliary sinks.
    X = frozenset(product(range(6), repeat=2))
    Y = frozenset(range(64))

    def read(x, y, i):
        return (x[i] & 1) ^ ((y >> (3*i + x[i]//2)) & 1)

    graph = []
    paths = []

    def node(a, b, children=(), answer=None):
        assert a and b
        if children:
            assert len(children) == 2
            assert all(any(x in graph[j][0] and y in graph[j][1] for j in children)
                       for x in a for y in b)
        else:
            assert all(read(x, y, 0) == answer for x in a for y in b)
        index = len(graph)
        graph.append((frozenset(a), frozenset(b), children, answer))
        paths.append(sum(paths[j] for j in children) if children else 1)
        return index

    def base(a):
        addresses = sorted({x[0] for x in a})
        if len(addresses) == 1:
            x = next(iter(a))
            sons = tuple(node(a, {y for y in Y if read(x, y, 0) == bit},
                              answer=bit) for bit in (0, 1))
        else:
            left = {x for x in a if x[0] in addresses[:len(addresses)//2]}
            sons = (base(left), base(a-left))
        return node(a, Y, sons)

    common = base(X)
    old_root = common
    # These sinks are both reachable before deletion. They are processed
    # after the base subgraph. Earlier stored products must remain intact.
    thin_row = node({(0, 1)}, Y - {y for y in Y if y & 1}, answer=0)
    thin_col = node({x for x in X if x[0] == 0}, {0}, answer=0)
    for _ in range(levels):
        left = node({x for x in X if x[1] <= 1}, Y, (common, thin_row))
        right = node({x for x in X if x[1] >= 1}, Y, (common, thin_col))
        common = node(X, Y, (left, right))
    assert paths[common] == (paths[old_root]+2) * (1 << levels) - 2

    # Small local parameters r=2, t=2, delta=1/36, eta=2/64.
    # These exercise the operations independently of the asymptotic theorem.
    live_x, live_y = X, Y
    saved, enter = [], []
    for i, (a, b, _, _) in enumerate(graph):
        u, v = a & live_x, b & live_y
        states, table, discard = [], {}, set()
        if i == common:
            states = [(u, v, (), ())]
        else:
            while len(u) > 1:
                # Largest eligible coordinate set. At size two every address
                # pattern has mass 1/len(u), so the test is exact.
                assert len(u) > 4
                options = [(j, z) for j in range(2) for z in range(6)
                           if 2 * sum(x[j] == z for x in u) >= len(u)]
                if options:
                    j, z = options[0]
                    fixed, group = (j,), frozenset(x for x in u if x[j] == z)
                else:
                    fixed, group = (), u
                u = u - group
                x = next(iter(group))
                for pattern in product(range(2), repeat=len(fixed)):
                    cell = frozenset(y for y in v
                                     if tuple(read(x, y, j) for j in fixed) == pattern)
                    if len(cell) < 2:
                        discard.update(cell)
                    else:
                        state = (group, cell, fixed, pattern)
                        states.append(state)
                        for pair in product(group, cell):
                            assert pair not in table
                            table[pair] = state
            live_x = live_x - u
            live_y = live_y - discard
            assert all(pair in table for pair in product(a & live_x, b & live_y))
        saved.append(states)
        enter.append(table)
    assert X - live_x == {(0, 1)} and Y - live_y == {0}
    assert saved[old_root] == [(X, Y, (), ())]
    assert saved[common] == [(live_x, live_y, (), ())]
    assert not saved[thin_row] and not saved[thin_col]

    # Verify the source induction at every saved product, including the
    # enlarged cubes and all assignments to the newly requested positions.
    for i, states in enumerate(saved):
        _, _, children, answer = graph[i]
        for a, b, last, values in states:
            assert len(last) < 2
            word = {tuple(read(x, y, j) for j in range(2)) for x, y in product(a, b)}
            expected = {z for z in product((0, 1), repeat=2) if
                        tuple(z[j] for j in last) == values}
            if not children:
                assert word == expected and all(z[0] == answer for z in expected)
                continue
            j, k = children
            u, v = graph[j][:2]
            if 2*len(a & u) < len(a):
                child, rows, cols = k, a-u, b
            elif 2*len(b & v) < len(b):
                child, rows, cols = k, a, b-v
            else:
                child, rows, cols = j, a & u, b & v
            assert all(pair in enter[child] for pair in product(rows, cols))
            for x in sorted(rows):
                nxt = {enter[child][x, y][2] for y in cols}
                assert len(nxt) == 1
                fixed = nxt.pop()
                reached = {enter[child][x, y][3] for y in cols}
                required = {tuple(z[j] for j in fixed) for z in expected}
                if reached == required:
                    break
            else:
                raise AssertionError('no simultaneous row for the short request')
    print('physical vertices, paths, saved products, deleted rows and columns:',
          len(graph), paths[common], sum(map(len, saved)), len(X-live_x), len(Y-live_y))


def parameters():
    count = tight = odd = 0
    for t, d, K in product(range(1, 33), range(1, 49), (1, 7)):
        # Locate the least allowed m without floating-point powers.
        base = 4096*K*(t+d)
        bound = (base**t) << d
        lo, hi = 0, base << ((d+t-1)//t)
        while lo+1 < hi:
            mid = (lo+hi)//2
            if mid**t < bound:
                lo = mid
            else:
                hi = mid
        assert lo**t < bound <= hi**t
        tight += hi**t == bound
        odd += hi % 2
        r, k = 384*K*(t+d), 9*t+4*d+10
        eta_inv = 1 << (9*t+3*d+6)
        delta_inv = 1 << (d+2)
        for m in (hi, hi+1):
            M = m//2
            assert M >= 16 and (2*M)**t >= (4*r)**t << d
            assert delta_inv * r**t <= (2*M)**t
            assert t + 1 <= k <= 14*(t+d)
            assert 4*k*eta_inv <= 1 << (27*(t+d))
            assert r >= 12*K*27*(t+d)
            assert 2 * eta_inv * delta_inv == 1 << (k-1)
            count += 1
    print('length tests, exact thresholds, odd minima:', count, tight, odd)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so assertions are active.')
    compression()
    planting()
    witnesses()
    terminal_order()
    short_certificates()
    covers()
    diamonds()
    parameters()
