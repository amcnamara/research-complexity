"""Small checks for cyclic dependencies and editing unread coordinates."""
from itertools import combinations, product
from math import isclose, sqrt
from random import Random


def tilts():
    # Two successor and two predecessor records. Filler inputs may coincide.
    p = (3-sqrt(5))/2
    words = list(range(32))
    prob = {v: p**v.bit_count()*(1-p)**(5-v.bit_count()) for v in words}
    outputs = [(0, 0), (1, 0), (0, 1), (1, 1)]
    # With four labels every triple hits one of the two tracked outputs.
    # A fifth label lets a path terminate outside that set.
    triples = [sum(1 << j for j in t) for t in ((0, 2, 3), (1, 2, 3), (2, 3, 4), (0, 1, 2))]
    counts = [0, 0, 0]
    worst = 0
    for masks in product(triples, repeat=4):
        arcs = {(i, j) for i, (s, _) in enumerate(outputs)
                for j, (t, c) in enumerate(outputs) if s != t and masks[i] >> c & 1}
        reciprocal = any((j, i) in arcs for i, j in arcs)
        reach = set(arcs)
        for k in range(4):
            reach.update([(i, j) for i in range(4) for j in range(4)
                          if (i, k) in reach and (k, j) in reach])
        kind = 2 if reciprocal else int(any((i, i) in reach for i in range(4)))
        counts[kind] += 1
        avg = 0
        for x, y in product(words, repeat=2):
            value = prob[x]*prob[y]
            for (side, c), mask in zip(outputs, masks):
                v, w = (y, x) if side else (x, y)
                q = 0.5*bool(v & mask)
                value *= q/p if w >> c & 1 else (1-q)/(1-p)
            avg += value
        if kind == 0:
            assert isclose(avg, 1, abs_tol=1e-12)
        if kind == 1:
            worst = max(worst, abs(avg-1))
    print("acyclic, longer cycle only, reciprocal, largest longer discrepancy", counts, worst)
    assert min(counts) and worst > 1e-6


def forest():
    # Constant leaves have no random variable. Filler leaves are all distinct.
    total = 0
    for h in (3, 4):
        q = 2*(h+1)
        variables = []
        for i in range(q):
            variables.append({i, (i+1) % q})
            for j in range(1, 6):
                variables.append({i} if i == 0 and j == 1 else {i, q+5*i+j})
        for t in range(1, h+1):
            for roles in combinations(range(len(variables)), t):
                seen = set().union(*(variables[r] for r in roles))
                assert len(seen) >= t + (1 not in roles)
                total += 1
        # The whole cycle forfeits one free index, whether or not a test is added.
        cycle = variables[::6]
        assert len(set().union(*cycle)) == q
        assert len(set().union(*cycle, variables[1])) == q
    print("proper slot selections", total)


def deletion():
    rng = Random(81602)
    n = 4
    q = 8
    low = (1 << n)-1
    total = killed = 0
    for _ in range(90):
        # Every record uses only one of four ordered triples on the base.
        def random_map():
            rows = [(rng.sample(range(n), 3), 2*rng.randrange(128)) for _ in range(n+q)]
            def bit(x, row):
                names, table = row
                address = sum(((x >> c) & 1) << j for j, c in enumerate(names))
                return (table >> address) & 1
            return [sum(bit(x, r) << j for j, r in enumerate(rows)) for x in range(1 << n)]

        s, p = random_map(), random_map()
        comp = [p[s[x] & low] for x in range(1 << n)]
        projected = [x for x, v in enumerate(comp) if x == v & low]
        actual = [x for x in range(1 << (n+q)) if x == comp[x & low]]
        assert sorted(x & low for x in actual) == projected
        for x in projected:
            j = (x & -x).bit_length()-1 if x else 0
            solutions = []
            for v in range(1 << q):
                sguard = ((x >> j) & 1) & (1-((v >> 1) & 1))
                sguard |= sum(((v >> (i+1)) & 1) << i for i in range(2, q, 2))
                after = sum(((sguard >> ((i+1) % q)) & 1) << i for i in range(1, q, 2))
                if v == after:
                    solutions.append(v)
            assert solutions == ([] if x else [0])
            killed += bool(x)
            total += 1
    print("projected tails checked, nonzero exclusions", total, killed)


if __name__ == "__main__":
    tilts()
    forest()
    deletion()
