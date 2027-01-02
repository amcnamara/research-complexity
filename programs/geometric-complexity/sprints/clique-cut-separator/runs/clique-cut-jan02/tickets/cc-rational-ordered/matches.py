"""Small exact controls for match.md. No separator is searched for."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import comb, factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from controls import moments, loss  # noqa: E402


def masks(m, s, p):
    filler = set(range(3*m, 4*m-s))
    for a in combinations(range(m), s):
        yield frozenset(filler | set(a) | {m+p[i] for i in a} |
                        {2*m+i for i in range(m) if i not in a})


def profiles():
    count = 0
    for m, s in [(4, 1), (5, 2)]:
        k = 6*m
        base = None
        choices = {}
        for p in permutations(range(m)):
            law = {a: Q(1, comb(m, s)) for a in masks(m, s, p)}
            h, z = moments(law, k)
            if base is None:
                base = h
            assert h == base
            # Only two types of cells communicate anything about p.
            for (i, j), value in z.items():
                flag = None
                if i < m and m <= j < 2*m:
                    flag = p[i] == j-m
                if m <= i < 2*m and 2*m <= j < 3*m:
                    flag = p[j-2*m] == i-m
                assert choices.setdefault((i, j, flag), value) == value
            for i in range(m):
                for j in (i, m+p[i]):
                    assert loss(h, z, (j, 2*m+i)) == z[j, 2*m+i] == 0
            # Integer paired fields with the uniform addition and cancellation.
            def encoded(a, cancel):
                return ((a.numerator*(comb(m, s)//a.denominator) << (32*m))
                        + comb(k-2, 2*m-2) + cancel, cancel)
            for offset in (0, 5, 1 << (33*m)):
                def read(i, j):
                    x, y = encoded(z[i, m+j], offset)
                    return x-y
                candidate = [max(range(m), key=lambda j: read(i, j)) for i in range(m)]
                assert tuple(candidate) == p
                assert set(masks(m, s, candidate)) == set(law)
                count += 1
    return count


def transcript(m, depth):
    """Count full permutations consistent with each stopped transcript."""
    limit = m//3
    c = m//2
    leaves = {}
    for perm in permutations(range(m)):
        used = set()
        replies = []
        row = 0
        while len(replies) < depth and sum(replies) < limit:
            col = (row + 2*len(replies) + 3*sum(replies)) % m
            while (row, col) in used:
                col += 1
                if col == m:
                    col = 0
                    row = (row+1) % m
            used.add((row, col))
            yes = perm[row] == col
            replies.append(yes)
            row = (row + 1 + int(yes)) % m
        leaves.setdefault(tuple(replies), []).append(perm)
    padded = {}
    successes = 0
    for bits, group in leaves.items():
        j = sum(bits)
        key = bits + (False,)*(depth-len(bits))
        assert key not in padded
        padded[key] = 1
        # Vary the reported restrictions between the transcripts.
        rows = list(range(m))
        start = sum(k for k, t in enumerate(bits) if t) % m
        active = (rows[start:]+rows[:start])[:limit]
        choices = [{(i+z+start) % m for z in range(c)} for i in active]
        hit = len(group) if j == limit else sum(
            all(p[i] in opts for i, opts in zip(active, choices)) for p in group)
        assert hit <= c**(limit-j)*factorial(m-limit)
        successes += hit
    assert successes <= c**limit * factorial(m-limit) * (1+Q(1, c))**depth
    return len(leaves)


def greedy():
    examples = 0
    for m, b in [(8, 2), (12, 3), (18, 2), (24, 3)]:
        s, goal = m//(2*b), m//3
        for width in range(s, b*s+1):
            # A balanced witness with a continuous weight and all its rotations.
            sets = [set((j+i) % m for j in range(width)) for i in range(m)]
            support = set()
            steps = 0
            while len(support) < goal:
                chosen = max(sets, key=lambda a: len(a-support))
                assert 2*len(chosen-support) >= s
                support.update(chosen)
                steps += 1
            assert steps*s <= 2*m
            examples += 1
    return examples


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Matched profiles and encodings", profiles())
    print("Stopped transcripts", sum(transcript(m, d) for m in (6, 7, 8) for d in (1, 4, 8)))
    print("Balanced support families", greedy())
