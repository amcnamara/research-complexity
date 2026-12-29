"""Enumerate placement and the aggregate link charge on two small catalogs.
The distribution is synthetic. Thresholds exercise both removal and retention.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product


def check():
    # Two entries in each level, each a random consecutive pair on a cycle.
    m = 10
    codes = range(m)
    table = [frozenset((i, (i+1) % m)) for i in codes]
    # A root x points to y and z from two slots. Another row goes y to z.
    # The repeated target z is demanded at the deeper level only once.
    req = [(x, y, z) for x, y, z in product((8, 9), (0, 1, 2, 3, 7), (4, 5, 6)) if (x+y+z) % 3]
    weights = {e: 1 + int(e[0] == 8 and e[2] == 5) for e in req}
    links = {}
    for x, y, z in req:
        literals = ((x, 0, y), (x, 1, z), (y, 0, z))
        links[x, y, z] = [frozenset(t for j, t in enumerate(literals) if (1 << j) & mask)
                           for mask in range(1, 8)]
    assignments = list(product(range(2), range(2, 4)))
    exposed = defaultdict(Counter)
    mass = removed = kept = signed = assignment_cost = violations = 0
    upper = Counter()
    marked = 0
    for state in product(codes, repeat=4):
        entries = [table[i] for i in state]
        count = Counter(x for e in entries for x in e)
        good = set()
        realized = defaultdict(list)
        for e in req:
            x, y, z = e
            for i, j in assignments:
                if y not in entries[i] or z not in entries[j]:
                    continue
                realized[e].append((i, j))
                v = count[x]+count[y]+count[z]-2 + bool(entries[i] & entries[j])
                violations += v
                signed += (1-v)*weights[e]
                if not v:
                    assert e not in good
                    good.add(e)
        load = Counter()
        for e in good:
            for b in links[e]:
                load[b] += weights[e]
        # Test a small cap for links specifying one of the three arrows.
        heavy = {b for b in load if len(b) == 1 and load[b] > 2}
        marked += len(heavy)
        for b, actual in load.items():
            targets = {t[-1] for t in b}
            # Drop designated demands for those targets. Retain all literal tests.
            charge = 0
            for e in req:
                if b not in links[e]:
                    continue
                _, y, z = e
                mult_y = 1 if y in targets else sum(y in row for row in entries[:2])
                mult_z = 1 if z in targets else sum(z in row for row in entries[2:])
                charge += weights[e]*mult_y*mult_z
            assert actual <= charge
        for e in good:
            mass += weights[e]
            if heavy.intersection(links[e]):
                removed += weights[e]
            else:
                kept += weights[e]
        for e in req:
            if not heavy.intersection(links[e]):
                continue
            for i, j in realized[e]:
                key = e, i, j, state[i], state[j]
                exposed[key][state] += 1
                assignment_cost += weights[e]
        upper[len(good)] += 1

    assert sum(upper.values()) == m**4
    assert marked and violations and signed <= mass
    assert mass == kept + removed and 0 < removed < assignment_cost and kept > 0
    # Check the representative-exposure charge by conditioning only on two pairs.
    worst = Fraction(0)
    total_weight = sum(weights.values())
    for cases in exposed.values():
        assert max(cases.values()) == 1
        worst = max(worst, Fraction(len(cases), m**2))
    assert Fraction(assignment_cost, total_weight*m**4) <= Fraction(4, m)**2 * worst
    assert 0 < worst < 1
    print("states, nonempty, marked links, violations", m**4, m**4-upper[0], marked, violations)
    print("placed, kept, removed, upper charge, worst conditional", mass, kept, removed,
          assignment_cost, worst)


if __name__ == '__main__':
    check()
