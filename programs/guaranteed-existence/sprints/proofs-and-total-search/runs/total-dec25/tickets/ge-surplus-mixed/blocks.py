"""Finite signed-word tests for the mixed-board restriction. Standard library only."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, prod


def sets(m):
    """Distinct traces of arbitrary literal tests on one capacity-one column."""
    return [()] + [(j,) for j in range(1, m+1)] + [
        (0,)+tuple(j+1 for j in range(m) if mask >> j & 1)
        for mask in range(1 << m)]


def table(i, j):
    if not i and not j:
        return F(1)
    return F(-1 if not i or not j or i == j else 1, 2)


def calibration():
    w = {(i, j): table(i, j) for i in range(5) for j in range(5)}
    total = [sum(c for pair, c in w.items() if len(set(pair)-{0}) == v)
             for v in range(3)]
    assert total == [1, -6, 6]
    cases = 0
    for a, b in product(sets(4), repeat=2):
        assert abs(sum(w[i, j] for i in a for j in b)) <= 1
        cases += 1
    print("four-label table", total, "boxes", cases)


def pattern(word):
    labels = {0: 0}
    return tuple(labels.setdefault(x, len(labels)) for x in word)


def extend(m, p, plain):
    """Construct by actual averaging over injections into m-1 labels."""
    active = 2*p if plain else p
    assert active < m
    weights = defaultdict(F)
    count = 0
    alphabet = range(5) if plain else range(2)
    for injection in permutations(range(1, m), active):
        count += 1
        for word in product(alphabet, repeat=p):
            if plain:
                assert p % 2 == 0
                value = prod(table(*word[h:h+2]) for h in range(0, p, 2))
                output = tuple(injection[4*(h//2)+x-1] if x else 0 for h, x in enumerate(word))
            else:
                value = prod(2 if x else -1 for x in word)
                output = tuple(x*y for x, y in zip(word, injection))
            weights[output] += value
    assert sum(weights.values()) == count
    per = {}
    for word in product(range(m), repeat=p):
        atom = weights[word]/count
        assert per.setdefault(pattern(word), atom) == atom
    lifted = {word: per[pattern(word)] for word in product(range(m+1), repeat=p)}
    assert all(max(word.count(i) for i in range(1, m+1)) <= 1+plain
               for word, value in lifted.items() if value)
    expected = integral(m, p, plain)
    assert sum(lifted.values()) == expected
    return lifted


def integral(m, p, plain):
    # Integrate in powers of x without enumerating label patterns.
    block = [6, -6, 1] if plain else [2, -1]
    poly = [1]
    for _ in range(p//(len(block)-1)):
        out = [0]*(len(poly)+len(block)-1)
        for i, c in enumerate(poly):
            for j, b in enumerate(block):
                out[i+j] += c*b
        poly = out
    return m*sum(F(c, m-p+j) for j, c in enumerate(poly))


def peaks(w, m, p):
    """All ordinary traces. An empty-row column is one avoiding some label."""
    traces = sets(m)
    full = set(range(1, m+1))
    top, chosen, empty, columns = -1, None, 0, 0
    for box in product(traces, repeat=p):
        val = sum((w[word] for word in product(*box)), F(0))
        if abs(val) > top:
            top, chosen = abs(val), (box, val)
        if not full.issubset(set().union(*box)):
            empty = max(empty, abs(val))
            columns += 1
    return top, empty, chosen, columns, len(traces)**p


def stabilized(m, p, plain):
    w = extend(m, p, plain)
    mass = sum(w.values())
    ordinary, empty, (box, val), cols, traces = peaks(w, m, p)
    assert empty <= 1 and ordinary >= mass > 0
    v = {word: c/val if all(i in s for i, s in zip(word, box)) else F(0)
         for word, c in w.items()}
    op, ep = peaks(v, m, p)[:2]
    assert sum(v.values()) == op == 1 and ep <= 1/mass
    print(f"m={m} p={p} plain={plain} traces={traces} empty traces={cols} "
          f"mass={mass} ordinary={ordinary} empty={empty} stabilized empty={ep}")
    return op, ep, mass


def range_checks():
    for K in range(5, 161):
        b = K//5
        assert integral(K, 2*b, True) >= F(K, 200)*F(9, 10)**3*F(101, 100)**b
    for n in range(10, 101):
        for K in range(5, n//2+1):
            m, p = 2*n-K, n-2*(K//5)
            delta = 2*p-m
            assert m-p >= 2 and 5*delta >= K
            # Integral (7) by expansion at x=1 and the half-binomial tail.
            d = m-p
            a = sum(F(comb(p, j), d*comb(d+j, j)) for j in range(p+1))
            assert a*m*comb(m-1, p) == sum(comb(m, j) for j in range(p+1))
    print("exact price and deficit checks passed")


if __name__ == "__main__":
    calibration()
    # A concrete disjoint restriction on 10 rows and 5 holes, 5 plain.
    op, ep, mp = stabilized(5, 2, True)
    of, ef, mf = stabilized(5, 3, False)
    assert max(ep*of, op*ef)*min(mp, mf) <= 1
    print(f"product trace pairs={len(sets(5))**5} peak={max(ep*of, op*ef)}")
    range_checks()
