"""Small finite controls for the pair-label task. Python 3.10+, no packages."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb


def bit(mask, i):
    return (mask >> i) & 1


def members(mask):
    return (i for i in range(mask.bit_length()) if bit(mask, i))


def dot(a, b):
    return (a & b).bit_count() % 2


def exposed(n, g):
    return sum(1 << (n * i + j) for i in members(g) for j in members(g) if i != j)


def exhaustive_gate():
    # Two positions, one slot, four ordered labels including loops.
    # Scalar blocks, identity color. For each true R, W-R ranges over
    # all maps H -> F_2^4. Thus varying R off its diagonal is immaterial.
    n = 2
    masks = range(1 << n)
    labels = n * n
    vectors = range(1 << labels)
    escape = Counter()
    legal = errors = true_hits = 0
    for g in masks:
        requested = exposed(n, g)
        normal = 15 ^ requested
        assert bit(normal, 0)
        space = [z for z in vectors if dot(normal, z) == 0]
        # The low bit is fixed by the other three in the hyperplane.
        assert sorted(z >> 1 for z in space) == list(range(8))
        for rows in product(range(8), repeat=4):
            diff = {z: sum(dot(r, z >> 1) << j for j, r in enumerate(rows))
                    for z in space}
            equal = not any(rows)
            detect = sum(dot(out, f) for out in diff.values() for f in vectors)
            passing = Fraction(256 - detect, 256)
            if equal:
                assert passing == 1
            else:
                escape[passing] += 1
            observed_change = sum(bit(diff[1 << j], j) << j for j in members(requested))
            for s in masks:
                marked = exposed(n, s)
                hit = s & g
                if not hit:
                    continue
                assert bool(marked & requested) == (hit.bit_count() >= 2)
                h = ((marked ^ observed_change) & requested) == 0
                for table in masks:
                    beta = bit(table, min(members(hit))) if equal and h else 0
                    for i in members(hit):
                        answer = int(equal and h) * bit(table, i)
                        assert beta == answer
                        assert answer == int(equal and hit.bit_count() == 1) * bit(table, i)
                        assert not (h and bit(table, i) and not answer) or passing**9 < Fraction(1, 3)
                        true_hits += answer
                        errors += int(h and bit(table, i) and not answer)
                        legal += 1
    assert sum(escape.values()) == 4 * (2**12 - 1)
    assert max(escape) == Fraction(7, 8)
    print("Proposed nonzero differences by escape rate",
          {str(r): count for r, count in sorted(escape.items())})
    print("Legal cases, true ones, false ones before testing", legal, true_hits, errors)


def check_slots():
    # Three positions and two slots. For a fixed column, z outside
    # the changed slot has zero contribution to every difference.
    # Check each slot separately, then combine two possibly different
    # sets. The product of the per-slot bijections is the full split.
    n = 3
    labels = n * n
    all_bits = (1 << labels) - 1
    masks = range(1 << n)
    distinct = set()
    unseen = changes = 0
    for g in masks:
        requested = exposed(n, g)
        normal = all_bits ^ requested
        distinct.add(requested)
        space = [z for z in range(1 << labels) if dot(z, normal) == 0]
        assert len(space) == 1 << (labels - 1)
        assert all((1 << j) in space for j in members(requested))
        for j in members(normal):
            seen = set()
            for row in range(1 << labels):
                x = bit(row, j)
                residual = row ^ (x * normal)
                assert not bit(residual, j)
                seen.add((residual, x))
                for y in range(2):
                    new = residual ^ (y * normal)
                    assert bit(new, j) == y
                    assert (new ^ row) == ((y ^ x) * normal)
                    changes += 1
            assert len(seen) == 1 << labels
            for delta in (0, normal):
                assert all(dot(z, delta) == 0 for z in space)
    for s, g, h in product(masks, repeat=3):
        if (s & g).bit_count() == (s & h).bit_count() == 1:
            assert not (exposed(n, s) & (exposed(n, g) | exposed(n, h)))
            unseen += exposed(n, s).bit_count()
    print("Different exposed sets, column changes, two-slot omissions",
          len(distinct), changes, unseen)


def exceptions():
    # All nonempty families of subsets of size at least two on four points.
    n = 4
    sets = [g for g in range(1 << n) if g.bit_count() >= 2]
    tested = max_rounds = 0
    for code in range(1, 1 << len(sets)):
        family = [sets[i] for i in members(code)]
        for s in range(1 << n):
            eligible = [g for g in family if (g & s).bit_count() == 1]
            for budget in range(1, n + 1):
                union = 0
                sent = []
                for g in eligible:
                    if (g & ~union).bit_count() >= budget:
                        sent.append((family.index(g), (g & s).bit_length() - 1))
                        union |= g
                assert len(sent) <= n // budget
                max_rounds = max(max_rounds, len(sent))
                rebuilt = known = 0
                for index, pos in sent:
                    rebuilt |= family[index]
                    known |= 1 << pos
                assert rebuilt == union and known == union & s
                for g in eligible:
                    candidates = (g & known) or (g & ~rebuilt)
                    assert 0 < candidates.bit_count() <= budget
                    assert (g & s) & ~candidates == 0
                    tested += 1
    print("Set families, singleton list tests, maximum rounds",
          (1 << len(sets)) - 1, tested, max_rounds)


def rectangles():
    # Both sides have prescribed sizes; separate fillers leave a common
    # pool. Every matched pair has two hits, every crossed pair at most one.
    n, s, g = 10, 3, 6
    left = set(range(s - 2))
    right = set(range(s - 2, s + g - 4))
    pool = set(range(n)) - left - right
    pairs = [set(edge) for edge in combinations(pool, 2)]
    for a, b in product(pairs, repeat=2):
        assert len(left | a) == s and len(right | b) == g
        assert (len((left | a) & (right | b)) >= 2) == (a == b)
    assert len(pairs) == comb(n - s - g + 4, 2)
    print("Isolated two-hit diagonal pairs, crossed pairs", len(pairs), len(pairs)**2 - len(pairs))


def scale():
    # Pure arithmetic at a size with integral budgets. No large tables.
    n = 1 << 24
    p, q, s = n >> 16, n >> 21, n >> 12
    assert max(n + 10*n**7, 48 + 2*n + 10*n**3*(n**4-1), 24) <= n**8
    assert p == s // 16 and Fraction(24*q, s) == Fraction(3, 64)
    # Color union bound: 2^(6N)/4 >= 2 k 2^N.
    assert 6*n - 2 >= 1 + 48 + n
    # N^2 2^(-2N) and exp(N ln 2 - 2 N^(3/2)) each at most 1/1024.
    assert 2*n - 48 >= 10 and 2*n*4096 - n >= 10
    lower = Fraction(1, 5) - Fraction(1, 64) - Fraction(2, 1024)
    upper = Fraction(7, 64) + Fraction(3, 16)**p
    assert lower > Fraction(1, 8) > upper
    print("N, p, q, list lower bound, upper below", n, p, q, lower, "1/8")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    exhaustive_gate()
    check_slots()
    exceptions()
    rectangles()
    scale()
