"""Small exhaustive identities for calls.md, population.md and depth.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial

BITS = (0, 1)


def sets(domain, n):
    return tuple(map(frozenset, combinations(domain, n)))


def prefixes(n, c):
    # Average first over a uniform marked set, then an ordering beginning there.
    universe = frozenset(range(n))
    beta = Q(2, 5)
    law = Counter()
    for marks in sets(universe, c):
        for front in permutations(marks):
            for back in permutations(universe - marks):
                order = front + back
                for i in range(n + 1):
                    hit = frozenset(order[:i])
                    assert (marks <= hit) == (i >= c)
                    law[hit] += (comb(n, i) * beta**i * (1-beta)**(n-i)
                                 / factorial(n))
    assert len(law) == 2**n
    for hit, prob in law.items():
        assert prob == beta**len(hit) * (1-beta)**(n-len(hit))
    return len(law)


def slot_lifts(d, slots):
    choices = sets(range(2*d), d)
    lower, upper = Counter(), Counter()
    for base in product(choices, repeat=slots):
        for label in range(slots):
            for z in set(range(2*d)) - base[label]:
                active = list(base)
                active[label] = active[label] | {z}
                lower[base] += 1
                upper[label, tuple(active)] += 1
                assert sum(x != y for x, y in zip(base, active)) == 1
                assert all(len(x) == d + (i == label)
                           for i, x in enumerate(active))
    # Each low pattern has d * slots distinct places for the distinguished
    # zero, and each high pattern d+1 choices for its distinguished one.
    assert set(lower.values()) == {d*slots}
    assert set(upper.values()) == {d+1}
    assert len(upper) == slots * comb(2*d, d+1) * len(choices)**(slots-1)
    return sum(lower.values())


def drops(n):
    count = 0
    for low in product(tuple(product(BITS, repeat=2)), repeat=n):
        for high in product(tuple(product(BITS, repeat=2)), repeat=n):
            if not all(a <= b and c <= d for (a, c), (b, d) in zip(low, high)):
                continue
            a = any(p and z for p, z in low)
            k = all(p or z for p, z in low)
            A = any(p and z for p, z in high)
            K = all(p or z for p, z in high)
            # Even allow the two unpadded outputs to be arbitrary.
            for pos, neg in product(BITS, repeat=2):
                value = a or (k and pos)
                dual = k and (a or neg)
                assert dual <= K
                if value and not A:
                    assert low == high and k and not a and pos
                if not A:
                    # Partial primary variant. Check the maximum enlargement.
                    extra = sum(not p and q for (p, _), (q, _) in zip(low, high))
                    assert extra <= sum(not (p or z) for p, z in low)
                count += 1
    return count


def rows(c, B):
    # Occupied flags of a possible accepting subgraph. Compare all patterns.
    patterns = list(product(range(B), repeat=c))
    count = 0
    for flags in product(BITS, repeat=c*B):
        full = sum(all(flags[i*B:(i+1)*B]) for i in range(c))
        compatible = 0
        for sigma in patterns:
            if all(z == sigma[i] or flags[i*B+z]
                   for i in range(c) for z in range(B)):
                compatible += 1
        assert compatible in (0, B**full)
        count += len(patterns)
    return count


def private_parts():
    # Two left and two right real vertices. Enumerate any present edges,
    # including malformed arrays. The skip is left vertex 2.
    for slots in product(BITS, repeat=4):
        for demand in BITS:
            ok = any((not demand if i == 2 else slots[2*i+j])
                     for i in range(3) for j in range(2))
            assert ok == (not demand or any(slots))
    for row in product(BITS, repeat=5):
        fills = [q for q in product(BITS, repeat=5)
                 if sum(q) <= 1 and all(a or b for a, b in zip(row, q))]
        assert bool(fills) == (sum(row) >= 4)
        if sum(row) == 4:
            assert len(fills) == 1 and all(a != b for a, b in zip(row, fills[0]))
    return 64


def transitions(n):
    # All zero, one-hot and two-hot flags. Compare compatible records to DP.
    count = 0
    records = [r for r in product(tuple(product(BITS, repeat=2)), repeat=n)
               if r[0][0] == 0 and r[-1][0] == r[-1][1] and
               all((s ^ t) == w for (s,t), (w,_) in zip(r, r[1:]))]
    for flags in product(tuple(product(BITS, repeat=2)), repeat=n):
        even, odd = True, False
        for a, b in flags:
            even, odd = ((a and even) or (b and odd),
                         (a and odd) or (b and even))
        assert bool(even) == any(all(f[t] for f, (_, t) in zip(flags, r))
                                 for r in records)
        if all(a+b == 1 for a, b in flags):
            assert bool(even) == (sum(b for _, b in flags) % 2 == 0)
        count += 1
    return count


def tag(bits, g):
    # Exhaust every malformed assignment to repeated orientation pairs.
    size = g+1
    count = 0
    for raw in product(tuple(product(BITS, repeat=2)), repeat=bits*size):
        if sum(a+b for a,b in raw) > bits*size+g:
            continue
        orientations = [[z for z in BITS if all(pair[z] for pair in raw[i:i+size])]
                        for i in range(0, len(raw), size)]
        if all(orientations):
            assert all(len(v) == 1 for v in orientations)
            count += 1
    return count


if __name__ == "__main__":
    print("prefix laws", sum(prefixes(6, c) for c in (1, 2, 4)))
    print("switches", slot_lifts(2, 4))
    print("comparable cases", drops(4))
    print("row comparisons", rows(3, 4))
    print("part cases", private_parts(), "paired strings", transitions(6))
    print("passing tags", tag(3, 2))
