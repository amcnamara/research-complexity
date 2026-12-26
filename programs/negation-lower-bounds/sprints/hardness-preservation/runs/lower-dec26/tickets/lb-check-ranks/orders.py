"""Exact weighted tests of (1) and full wire tables on reconvergent DAGs."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb


def weak_orders(m, k):
    # Compress occupied ranks without disturbing either strict order or ties.
    for d in range(1, min(k, m)+1):
        weight = comb(k, d)
        for x in product(range(1, d+1), repeat=m):
            if len(set(x)) == d:
                yield x, d, weight


def route(colors, gates):
    m = len(colors)-2
    src = list(range(m+2))
    choices, ties, edges = [], [], []
    for a, b, high in gates:
        i, j = src[a], src[b]
        u, v = colors[i], colors[j]
        take_b = v > u if high else v < u
        src.append(j if take_b else i)
        choices.append(take_b)
        ties.append(u == v)
        if u == v and i != j:
            assert max(i, j) < m
            edges.append(tuple(sorted((i, j))))
    return src, (tuple(choices), tuple(ties)), edges


def tables(colors, gates, src, marked, cut):
    # One truth table over all free bits. Each entry in the resulting
    # array is the whole function at a gate, including unused gates.
    m = len(colors)-2
    free = [i for i in range(m) if colors[i] == cut and i not in marked]
    width = 1 << len(free)
    top = (1 << width)-1
    values = [top if r > cut else 0 for r in colors]
    for j, i in enumerate(free):
        values[i] = sum(((word >> j) & 1) << word for word in range(width))
    for a, b, high in gates:
        values.append(values[a] | values[b] if high else values[a] & values[b])
    assert values == [values[i] for i in src]
    return len(free), width


def census(name, m, gates):
    s = len(gates)
    k = 1 << (1+(8*s+m-1)//m)
    records, tied_edges = Counter(), {}
    bad = total = completions = orders = 0
    first_two = all_three = tie_three = 0
    for x, d, weight in weak_orders(m, k):
        orders += 1
        total += weight
        # Even positions name levels, odd positions name gaps.
        colors = tuple(2*r for r in x)+(0, 2*d+2)
        src, code, edges = route(colors, gates)
        assert tied_edges.setdefault(code, edges) == edges
        marked = {i for pair in edges for i in pair}
        if 2*len(marked) >= m:
            bad += weight
            records[code] += weight
        if name == "minima":
            choices, ties = code
            if not any(choices[:2]):
                first_two += weight
                if not choices[2]:
                    all_three += weight
                    if ties[2]:
                        tie_three += weight
        if name.startswith("shared") and d == 1:
            assert {(0, 1), (1, 2), (0, 2)} <= set(edges)
            assert len(edges) > len(set(edges))
        best = 0
        for cut in range(1, 2*d+2):
            if cut % 2 and k == d:
                continue
            live, n = tables(colors, gates, src, marked, cut)
            completions += n
            best = max(best, live)
        if 2*len(marked) < m:
            assert 2*k*best >= m

    assert total == k**m
    assert len(tied_edges) <= 4**s
    assert all(n <= k**(m-(m+3)//4) for n in records.values())
    assert bad**4 * k**m <= 2**(8*s) * total**4
    assert (1 << (8*s+m)) <= k**m
    print(name, "K, orders, records, completions, probability",
          k, orders, len(tied_edges), completions, Fraction(bad, total))
    if name == "minima":
        # The two minima both came from the first child. Also test the
        # longer transcript requiring the final comparison to do the same.
        before = Fraction(tie_three, first_two)
        after = Fraction(tie_three, all_three)
        assert before == Fraction(2*(2*k+1), 3*k*(k+1))
        assert after == 2*before/(1+before) > before > Fraction(1, k)
        print("tie given two and three first children", before, after)
    if name == "disjoint":
        assert Fraction(bad, total) == Fraction(1, k*k)
    return bad, total


if __name__ == "__main__":
    assert __debug__
    census("single", 1, [])
    census("empty", 6, [])
    census("disjoint", 6, [(0, 1, False), (2, 3, True)])
    census("minima", 5, [(0, 1, False), (2, 3, False), (7, 8, False)])
    # Six raw inputs, constants at 6 and 7. Gate 8 feeds several later
    # gates. At equal ranks 0 wins against 1 and loses to 2.
    gates = [(0, 1, False), (1, 2, True), (2, 0, False),
             (8, 9, True), (8, 8, False), (10, 12, False),
             (3, 4, True), (14, 5, False), (11, 15, False),
             (13, 16, True), (17, 6, True), (7, 18, False)]
    census("shared", 6, gates)
    census("shared reversed", 6, [(b, a, op) for a, b, op in gates])
