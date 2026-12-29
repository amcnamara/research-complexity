"""Exact finite controls for sampling.md, cycles.md and transition.md.

All lists below are synthetic.  The position labelled 0 is the first position.
Use python3 -B, without -O, for the assertions.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial, prod


def subsets(items):
    for k in range(len(items)+1):
        yield from combinations(items, k)


def joins():
    # Each live slot has been labelled by its destination, eliminating C and D.
    # A 0 target enters the other segment, while -1 stands for any dead name.
    orders = ((0, 1, 2), (0, 2, 1))
    choices = list(product(range(-1, 3), repeat=3))
    totals = Counter()
    for left, right in product(orders, repeat=2):
        prescribed = [dict(zip(a, a[1:]+a[:1])) for a in (left, right)]
        for x, y in product(choices, repeat=2):
            first = next((x[i] for i in left if x[i] != prescribed[0][i]), None)
            if first is None:
                if any(y[i] not in (-1, prescribed[1][i]) for i in right):
                    continue
                kind = "break" if -1 in y else "intact"
            elif first == -1:
                kind = "correction"
            else:
                continue
            dst = [6 if i < 0 else (3 if i == 0 else i) for i in x]
            dst += [6 if i < 0 else (0 if i == 0 else i+3) for i in y]
            tails = [t for t in range(64)
                     if all(((t >> i) ^ (t >> j)) & 1 == 0 for i, j in enumerate(dst))]
            if kind == "correction":
                assert tails and not any(t & 1 for t in tails)
            else:
                assert tails == ([0, 63] if kind == "intact" else [0])
            totals[kind, len(tails)] += 1
    assert sum(totals.values()) == 4 * (8 + (16+4+1)*64)
    print("joined cases by kind and number of tails", sorted(totals.items()))


def one_cycle(p):
    j = p[0]
    for size in range(1, len(p)+1):
        if j == 0:
            return size == len(p)
        j = p[j]
    raise AssertionError("not a permutation")


def conditioning():
    checked = cells = 0
    for n in range(1, 8):
        ids = tuple(range(n))
        cycles = []
        for p in permutations(ids):
            # Evaluate the alternating restriction sum directly from inversions.
            total = 0
            for sub in subsets(ids[1:]):
                if all(p[i] in sub for i in sub):
                    inversions = sum(p[i] > p[j] for i, j in combinations(sub, 2))
                    total += (-1)**(len(sub)+inversions)
            assert total == one_cycle(p)
            checked += 1
            if total:
                cycles.append(p)
        assert len(cycles) == factorial(n-1)
        for b in range(1, n+1):
            targets = Counter()
            for keep in combinations(ids, b):
                patterns = Counter()
                for p in cycles:
                    targets[tuple(sorted(p[i] for i in keep))] += 1
                    patterns[tuple(p[i] for i in ids if i not in keep)] += 1
                assert set(patterns.values()) == {factorial(b-1)}
                cells += len(patterns)
            assert len(targets) == comb(n, b) and set(targets.values()) == {len(cycles)}
    print("cycle indicators", checked, "conditional cells", cells)


def tensor():
    # Compare the moment expansion to the squared norm of the permutation sum.
    slots = [(1, 2, -2), (1, -3, 1), (1, 0, 3), (1, 1, 2), (1, -1, -2)]
    samples = 0
    for use in subsets(slots):
        l = len(use)
        moment_terms = Counter()
        norm = 0
        for word in product(range(3), repeat=l):
            moment_terms[tuple(sorted(word))] += prod(v[j] for v, j in zip(use, word))
            norm += sum(prod(v[j] for v, j in zip(perm, word))
                        for perm in permutations(use))**2
        moment = sum(c*c*prod(factorial(w.count(i)) for i in range(3))
                     for w, c in moment_terms.items())
        assert factorial(l)*moment == norm
        samples += 1
    print("symmetric tensor subsets", samples)


def weight(b, j):
    return prod(Q(2*b-i, j-i) for i in range(b+1) if i != j)


def projection():
    # Evaluate the selected multiplicity coefficients by inclusion-exclusion.
    # Frequency 0 is never weighted. Compare with the rule using the true
    # heavy set at all interpolation nodes before combining the node values.
    samples = extras = 0
    n = 10
    for b in (1, 2, 3):
        nodes = [Q(j, 2*b) for j in range(b+1)]
        coeff = [weight(b, j) for j in range(b+1)]
        assert sum(map(abs, coeff)) <= 12**b
        powers = [[w**k for k in range(n+1)] for w in nodes]
        values = [sum(c*row[h] for c, row in zip(coeff, powers)) for h in range(n+1)]
        assert values[:b+1] == [1]*(b+1)
        for w in nodes:
            for z in (-2, 0, 1, 2):
                y = (z-w)/(1-w)
                assert abs(y) <= 5 and w+(1-w)*y == z
        for word in combinations_with_replacement(range(5), n):
            counts = Counter(word)
            k = n-counts[0]
            for t in (2, 3):
                s = b+3
                heavy = tuple(i for i in range(1, 5) if counts[i] >= t)
                h = k-sum(counts[i] for i in heavy)
                observed = [Q(0)]*len(nodes)
                for take in subsets(heavy):
                    if sum(counts[i] for i in take) < s-b:
                        continue
                    for extra in subsets([i for i in heavy if i not in take]):
                        outside = sum(counts[i] for i in range(1, 5) if i not in take+extra)
                        e = sum(counts[i] for i in extra)
                        extras += bool(extra)
                        for j, row in enumerate(powers):
                            observed[j] += (-1)**len(extra)*row[e]*row[outside]
                assert observed == [row[h]*int(k-h >= s-b) for row in powers]
                multiplier = sum(c*f for c, f in zip(coeff, observed))
                assert multiplier == (values[h] if k-h >= s-b else 0)
                if k >= s and h <= b:
                    assert multiplier == 1
                samples += 1
    assert extras > 0
    print("multiplicity checks", samples, "terms with extra heavy letters", extras)


def repeated():
    # Sample distinct labels of a balanced sign vector without replacement.
    tests = 0
    for n in range(1, 9):
        for s in range(n+1):
            total = sum(prod(1 if j < n else -1 for j in sample)
                        for sample in combinations(range(2*n), s))
            assert total == (0 if s % 2 else (-1)**(s//2)*comb(n, s//2))
            tests += 1
    print("balanced repeated-frequency sums", tests)


if __name__ == "__main__":
    joins()
    conditioning()
    tensor()
    projection()
    repeated()
