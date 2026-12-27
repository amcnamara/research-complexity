"""Finite tests of the mask argument, literal separation and the nonlinear split."""

from itertools import combinations, product

from bypass import M, ALL, grow


def literal_test(graph):
    n = len(graph)
    incidence = [sum(1 << j for j, e in enumerate(graph) if v in e)
                 for v in sorted({x for e in graph for x in e})]
    cycles = [z for z in range(1 << n)
              if all((z & star).bit_count() % 2 == 0 for star in incidence)]
    # Constant slots have no response. Distinct edge types have distinct
    # nonzero signatures, even when the slots are complemented.
    signatures = {tuple((z >> j) & 1 for z in cycles) for j in range(n)}
    assert len(signatures) == n and (0,)*len(cycles) not in signatures
    assert all(set(ALL) - {a, b} for a in ALL for b in ALL)
    print("edge types", n, "even subgraphs", len(cycles))


def leading_sets(gate, rows, m):
    # For monomial X_{i,j}, j>0, use the basis 1 and [x_i=j].
    # A label of zero in the index vector means that variable is absent.
    terms = []
    for pattern in rows:
        choices = [(0, j) if j else (0,) for j in pattern]
        coeff = sum((gate >> rows.index(x)) & 1 for x in product(*choices)) % 2
        if coeff:
            terms.append({i for i, v in enumerate(pattern) if v in range(1, m)})
    top = max(map(len, terms))
    return [s for s in terms if len(s) == top]


def masks(m):
    # Vary the two edges on a three-vertex path, odd charge at the left.
    rows = list(product(range(m), repeat=2))
    spans = []
    for i, j in rows:
        x, y = 2 << i, 2 << (m+j)
        stars = (1 ^ x, x ^ y, y)
        spans.append({(a*stars[0]) ^ (b*stars[1]) ^ (c*stars[2])
                      for a, b, c in product(range(2), repeat=3)})
    pairs = {(i, j): {a ^ b for a in spans[i] for b in spans[j]}
             for i, j in combinations(range(len(rows)), 2)
             if sum(a != b for a, b in zip(rows[i], rows[j])) == 1}
    checked, bad = 0, 0
    for gate in range(1, (1 << len(rows))-1):
        flips = [space for (i, j), space in pairs.items() if (gate >> i ^ gate >> j) & 1]
        for delta in set.intersection(*flips):
            cells = [{j for j in range(m) if delta & (2 << (e*m+j))} for e in range(2)]
            if any(len(s) > 1 for s in cells):
                bad += 1
                continue
            cut = {i for i, s in enumerate(cells) if s}
            outside = {(gate >> i) & 1 for i, x in enumerate(rows)
                       if any(x[e] not in cells[e] for e in cut)}
            assert len(outside) <= 1
            assert all(cut <= D for D in leading_sets(gate, rows, m))
            checked += 1
    if m == 2:
        assert bad > 0
    else:
        assert bad == 0
    print("alphabet", m, "selector/difference pairs", checked, "multiple-cell exceptions", bad)


def nonlinear():
    # A branch guesses the three external values, then three complete
    # sibling tables. Each matching pattern is one leaf in the binary tree.
    node = grow((0, 1, 2), True, 1, iter((3, 4, 5)), [])
    _, children = node[2]
    bits = 3+3*M
    patterns, tests = set(), 0
    for p in range(1 << bits):
        external = [(p >> j) & 1 for j in range(3)]
        tables = [[(p >> (3+i*M+j)) & 1 for j in ALL] for i in range(3)]
        assert p not in patterns
        patterns.add(p)
        for d in range(bits):
            # At every split the matching bit gets the entire input.
            assert sum(p % (2 << d) == p % (1 << d) + (b << d) for b in (0, 1)) == 1
        for row in product(ALL, repeat=3):
            z = external + [tables[i][row[i]] for i in range(3)]
            parent = (sum(external) + 1) % 2
            defects = [(sum(z[e] for e in child[0]) + child[1]) % 2 for child in children]
            for on, match in product((0, 1), repeat=2):
                # Alice uses 'on' and the three indexed sibling addresses.
                # Bob independently emits (0, match) for every wire here.
                first, second, third = [(0, match)[on & f] for f in defects]
                carry = (0, match)[on & (defects[1] ^ defects[2])]
                assert (parent & on & match) == first ^ carry
                assert carry == second ^ third
                if not on or not match:
                    assert not (first or second or third)
            tests += 1
    assert len(patterns) == 2**bits
    print("nonlinear patterns", len(patterns), "split cases", tests)


if __name__ == "__main__":
    literal_test(list(combinations(range(4), 2)))
    literal_test(list(product(range(3), range(3, 6))))
    masks(2)
    masks(3)
    nonlinear()
