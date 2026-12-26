"""Finite controls for a common distribution and stability of the mean budget."""
from itertools import combinations_with_replacement, product


def score_lists(b, d, mass):
    # Each marginal is an unordered sample of scores 0 through 2d+1.
    # Counts of suffixes, with threshold zero suppressed.
    rows = [tuple(sum(z >= s for z in draw) for s in range(1, 2*d+2))
            for draw in combinations_with_replacement(range(2*d+2), mass)]
    # Odd cuts on forward links, even cuts on bridges.
    out = [sum(x[::2])-sum(x[1::2]) for x in rows]
    pairs = [(i, j, out[i]-out[j],
              max([0] + [a-c for a, c in zip(x[::2], y[::2])]))
             for i, x in enumerate(rows) for j, y in enumerate(rows)]
    bridge = {(i, j) for i, x in enumerate(rows) for j, y in enumerate(rows)
              if all(a <= c for a, c in zip(x[1::2], y[1::2]))}
    tests = tight = broken = 0
    for seq in product(pairs, repeat=b):
        good = all((p[1], q[0]) in bridge for p, q in zip(seq, seq[1:]))
        gain = sum(x[2] for x in seq)
        cap = d*mass+(d+1)*sum(x[3] for x in seq)
        if good:
            assert gain <= cap
            tests += 1
            tight += gain == cap
        elif gain > cap:
            broken += 1
    assert tight and broken
    return tests, tight, broken


def budgets():
    tests = mixed = 0
    for h in range(3, 81):
        b = 2**h-1
        for q in range(h):
            assert 4*h*(2**q-1) <= 3*q*b
            tests += 1
        if h > 6:
            continue
        # Triples of draws, signed accuracy and rank fractions in units 1/b.
        atoms = []
        for q in range(h+3):
            cap = min(2**q-1, b)
            for d in sorted({0, cap//2, cap}):
                for a in sorted({-b, 0, d}):
                    atoms.append((q, d, a))
        for law in combinations_with_replacement(atoms, 3):
            adv = sum(a for q, d, a in law)
            if adv < 0:
                continue
            low = sum(q for q, d, a in law if q < h)
            tail = sum(max(0, q-h) for q, d, a in law)
            high = sum(q >= h for q, d, a in law)
            twice_error = sum(b-a for q, d, a in law if q >= h)
            deficit = sum(b-d for q, d, a in law if q >= h)
            slack = b*sum(q for q, d, a in law)-h*adv
            assert b*(low+4*tail)+4*h*max(twice_error, deficit) <= 4*slack
            assert -3*slack <= h*(b*high-adv) <= slack
            mixed += 1
    return tests, mixed


if __name__ == "__main__":
    for parameters in [(2, 1, 3), (3, 2, 1)]:
        print("lists, equality, failures without bridges", parameters,
              score_lists(*parameters))
    print("integer bounds, three-draw laws", budgets())
