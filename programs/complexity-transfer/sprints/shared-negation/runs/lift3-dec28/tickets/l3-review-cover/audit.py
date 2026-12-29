"""Independent tests for the specified alternating pair. Standard library only."""
from itertools import combinations, product


def column():
    # Swap one edge of each K5. Vertex 0 is charged and has no crossing.
    # The last group consists of two isolated vertices in its induced graph.
    groups = [range(5), range(5, 8), range(8, 10)]
    edges = (set(combinations(range(5), 2)) | set(combinations(range(5, 10), 2)))
    edges -= {(3, 4), (8, 9)}
    edges |= {(3, 8), (4, 9)}
    owner = {v: i for i, group in enumerate(groups) for v in group}
    star = [sorted(e for e in edges if v in e) for v in range(10)]
    assert all(len(row) == 4 for row in star)
    border = sorted(e for e in edges if owner[e[0]] != owner[e[1]])
    special = (3, 8)
    table = {e: (0, 0) for e in edges}
    table[0, 3] = (1, 1)
    table[special] = (0, 1)

    # Bit s of a packed signal evaluates it with just the incidences in s
    # released. All internal addresses remain available at the bottom.
    free = [(v, e) for e in border if e != special for v in e]
    words = 1 << len(free)
    top = words-1
    all_words = (1 << words)-1
    released = {ve: sum(1 << s for s in range(words) if s >> j & 1)
                for j, ve in enumerate(free)}
    ports = {}
    for v, row in enumerate(star):
        for bits in product((0, 1), repeat=4):
            allowed = sum(table[e][x] for e, x in zip(row, bits)) % 2 == (v == 0)
            wire = all_words if allowed else 0
            for e, x in zip(row, bits):
                if x and (v, e) in released:
                    wire &= released[v, e]
            assert (wire >> top) == allowed
            assert allowed or not wire
            ports[v, bits] = wire

    # Build the actual boundary lists by enumerating internal addresses.
    # Check every entry against the product prediction and count binary gates.
    gates = expected = 0
    for group in groups:
        inside = sorted(e for e in edges if set(e) <= set(group))
        outside = [(v, e) for v in group for e in star[v] if e in border]
        expected += (1 << len(outside)) * (len(group)*(1 << len(inside))-1)
        for bits in product((0, 1), repeat=len(outside)):
            assignment = {e: x for (_, e), x in zip(outside, bits)}
            listed = 0
            for inner in product((0, 1), repeat=len(inside)):
                assignment.update(zip(inside, inner))
                term = all_words
                for v in group:
                    term &= ports[v, tuple(assignment[e] for e in star[v])]
                    gates += int(v != group[0])
                listed |= term
                gates += int(any(inner))
            predicted = all_words
            for (v, e), x in zip(outside, bits):
                if e == special:
                    if x != (v == 3):
                        predicted = 0
                elif x:
                    predicted &= released[v, e]
            assert listed == predicted
    assert gates == expected

    # Each variable incidence has a port witnessing each strict inclusion.
    for indicator in released.values():
        assert indicator in ports.values()
    print(f"One column, {words} words, {len(free)*words//2} strict lattice edges,"
          f" {gates} list-builder gates")


def selector(starts, d):
    """Represent each flag by the half-open interval of ranks activating it.

    Recount the binary gates on paths between NOTs from reachability
    in both directions. Use balanced OR layers, even on constant wires.
    """
    depth = (len(starts)-1).bit_length()
    n = 1 << depth
    bounds = starts + [d+1]*(n+1-len(starts))
    parents, cuts = [], set()

    def gate(*args):
        index = len(parents)
        parents.append(args)
        if len(args) == 1:
            cuts.add(index)
        return index

    flags = [(-1, 0, d+1)]
    for level in range(depth):
        stride = n >> (level+1)
        terms, intervals = [], []
        for i, (flag, low, high) in enumerate(flags):
            split = bounds[(2*i+1)*stride]
            assert low <= split <= high
            intervals.append((flag, low, split, high))
            terms.append(gate(flag, -1))
        while len(terms) > 1:
            terms = [gate(*terms[j:j+2]) for j in range(0, len(terms), 2)]
        right = terms[0]
        left = gate(right)
        flags = []
        for flag, low, split, high in intervals:
            flags.extend([(gate(flag, left), low, split),
                          (gate(flag, right), split, high)])
    assert [(a, b) for _, a, b in flags] == list(zip(bounds, bounds[1:]))
    above, below = cuts.copy(), cuts.copy()
    for i in reversed(range(len(parents))):
        if i in above:
            above.update(parents[i])
    for i, args in enumerate(parents):
        if below.intersection(args):
            below.add(i)
    assert len((above & below) - cuts) == (3*n-depth-7 if depth >= 2 else 0)
    assert len(cuts) == depth and len(parents) == 4*(n-1)
    return [j for j, (_, a, b) in enumerate(flags) for _ in range(a, b)]


def ranks(d):
    m = (d+2)//8
    k = m.bit_length()
    b = 2*m+1
    starts = [j*(d-1)//b for j in range(b)]
    ends = starts[1:]+[d-1]
    assert all(1 <= end-start <= 4 for start, end in zip(starts, ends))
    direct = selector(starts, d)
    keys = [starts[::2], [0]+starts[1::2]]
    limits = [ends[::2], [0]+ends[1::2]]
    separate = [selector(key, d) for key in keys]
    assert all(len(key) == m+1 for key in keys)
    # Compute the block label from the rank by integer division alone.
    required = []
    cases = 0
    for r in range(d+1):
        j = min(b-1, ((r+1)*b-1)//(d-1))
        assert j == direct[r]
        for live, good in ((False, False), (True, False), (True, True)):
            if live and not good and r >= d-1:
                continue
            cases += 1

            def clipped(a):
                return live and r >= a and (r >= a+4 or good)

            requested = tuple(live and (good or j % 2 != i) for i in (0, 1))
            if live and not good:
                required.append(requested)
            parity = bool(direct[r] & 1)
            for i, rail in enumerate((parity, not parity)):
                t = separate[i][r]
                single = live and (clipped(keys[i][t]) or r >= limits[i][t])
                joint = live and (clipped(starts[direct[r]]) or rail)
                assert single == joint == requested[i]
            assert all(requested) == good
    drops = [sum(any(x[i] > y[i] for i in coords)
                 for x, y in zip(required, required[1:]))
             for coords in ((0,), (1,), (0, 1))]
    assert drops == [m, m, 2*m]
    assert [a.bit_length() for a in drops] == [k, k, k+1]
    return cases


if __name__ == "__main__":
    column()
    # Odd totals stress the arithmetic only. Check both sides of powers of two.
    tests = set(range(6, 518))
    tests.update(8*m+s for i in range(6, 12) for m in (2**i-1, 2**i, 2**i+1)
                 for s in range(-2, 6))
    print(f"{len(tests)} totals, {sum(ranks(d) for d in sorted(tests))} rank cases")
