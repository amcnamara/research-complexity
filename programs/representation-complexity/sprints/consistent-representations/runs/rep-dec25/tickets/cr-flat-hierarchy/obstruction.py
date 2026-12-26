"""Check all aggregate covers in obstruction.md by exact rational arithmetic."""
from collections import Counter
from fractions import Fraction
from itertools import combinations

G = set(range(16))
S = {1, 2, 3, 4, 8, 12}
R = G - S
A = {x: 200 * (x in S) for x in G}
F = {x: A[x] or (416 if not x else 87) for x in G}


def plane(points):
    a, b, c, d = points
    return a ^ b ^ c ^ d == 0


def cover(required, sets, total):
    counts = Counter(x for h in sets for x in h)
    assert counts
    assert all(counts[x] * total >= w * counts.total() for x, w in required.items())


def run():
    assert sum(F.values()) == 2399 and sum(A.values()) == 1200
    assert all(0 <= A[i] <= F[i] for i in G)
    assert sum(min(x, 200) for x in F.values()) >= 8 * 200
    sides = [
        {i for i in G if ((i & a).bit_count() & 1) == bit}
        for a in range(1, 16) for bit in (0, 1)
    ]
    faces = [set(c) for c in combinations(G, 4) if plane(c)]
    for h in sides:
        support = h & S
        best = min(3, len(support))
        choices = [p for p in faces if p <= h and len(p & support) == best]
        cover({i: A[i] for i in h}, choices, sum(F[i] for i in h))
    for p in faces:
        for i in p:
            assert A[i] <= sum(F[j] for j in p - {i})
    projections = 0
    violations = 0
    ignored = 0
    for d in range(16):
        full = {i: F[i] * F[i ^ d] for i in G}
        clipped = {i: A[i] * A[i ^ d] for i in G}
        z = sum(full.values())
        if not d:
            assert z == 481177
            cover(clipped, [h for h in sides if len(h & S) == 4], z)
            continue
        folded = {i: A[i] + A[i ^ d] for i in G if i < (i ^ d)}
        heavy = max(folded, key=folded.get)
        choices = [h for h in combinations(folded, 4) if plane(h) and heavy in h]
        cover(folded, choices, sum(F.values()))
        projections += 1
        eligible = [h for h in sides if {heavy, heavy ^ d} <= h]
        assert all(all(i ^ d in h for i in h) for h in eligible)
        cover(clipped, eligible[:1], z)
        # Stronger comparisons, outside the relaxation.
        negative = sum(full[i] for i in R if (i ^ d) in R and i < (i ^ d))
        violations += int(negative < clipped[heavy])
        if d in S:
            skip = {heavy, heavy ^ d, 0, d}
            assert len(skip) == 4
            ignored += int(sum(full[i] for i in G - skip) < 4 * clipped[heavy])
    assert violations == ignored == 6
    assert Fraction(sum(F[i] for i in R), sum(F.values())) < Fraction(1, 2)
    print("slices, planes, quotient covers, product covers:",
          len(sides), len(faces), projections, projections + 1)
    print("failed signed and ignored comparisons:", violations, ignored)


if __name__ == "__main__":
    run()
