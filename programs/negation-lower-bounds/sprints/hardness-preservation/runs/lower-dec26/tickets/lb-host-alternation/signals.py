"""List-size and sign tests on passing profiles, including unrealized ones."""
from collections import Counter
from itertools import product, combinations
from random import Random

from profiles import rows
from quota import bits


def ways(c, r):
    return [a for a in product(*(range(z+1) for z in c)) if sum(c)-sum(a) == r]


def controls(m, q, d, k, sample, brute):
    rng = Random(713)
    stats = Counter()
    u = (1 << m)-1
    groups = rows(m, q)
    partition = [groups[i:i+q] for i in range(0, len(groups), q)]

    def profile(y):
        return tuple(tuple((s & y).bit_count() for s in row) for row in partition)

    def h(y):
        return any(a & y == a for a in images)

    images = {sum(1 << ((a*i+b) % m) for i in range(1, k+1))
              for a in range(1, m) for b in range(m)}
    known = {profile(x) for x in range(u+1)}
    feasible = {y: h(y) for y in range(u+1)}
    cap = [sum(c) for j in range(2*d+1) for c in combinations(bits(u), j)]
    active = set()
    picks = range(u+1) if not sample else rng.sample(range(u+1), sample)
    for y in picks:
        weight = y.bit_count()
        a = profile(y)
        for r in range(min(weight, d)+1):
            p = weight-r
            options = [ways(c, r) for c in a]
            candidates = product(*options) if not sample or not r else (
                tuple(rng.choice(opt) for opt in options) for _ in range(8))
            for b in candidates:
                stats["enabled"] += 1
                stats["unrealized"] += int(b not in known)
                signs = u
                conflicts = y
                for row, ac, bc in zip(partition, a, b):
                    full = sum(s for s, v, w in zip(row, ac, bc) if v > w)
                    conflicts &= full
                    # Construct N literally via all unions of at most d buckets.
                    for j in range(d+1):
                        for ix in combinations(range(q), j):
                            mask = sum(row[i] for i in ix)
                            quota = p-sum(bc[i] for i in ix)
                            for v in bits(u ^ mask):
                                if (y & ~(mask | v)).bit_count() < quota:
                                    signs &= ~v
                forced = y ^ conflicts
                assert signs == u ^ forced
                assert conflicts.bit_count() < 2*d
                stats["ambiguous"] += int(bool(conflicts))
                stats["large"] += int(conflicts.bit_count() > r)
                stats["small"] += int(conflicts.bit_count() < r)
                positive = u
                for row, bc in zip(partition, b):
                    for s, w in zip(row, bc):
                        for v in bits(s):
                            if (signs & (s ^ v)).bit_count() < s.bit_count()-w:
                                positive &= ~v
                assert positive & ~forced == 0
                if not r:
                    assert forced == y == positive and b == a
                stats["partial"] += int(positive != forced)
                # Adversarial signed extension adds all possible contradictions.
                lifted = feasible[positive] or bool(positive & signs)
                assert not lifted or feasible[y]
                if not r:
                    assert lifted == feasible[y]
                if brute:
                    test = forced.bit_count() <= p and all(
                        (positive & w) or (y & ~w).bit_count() > p or
                        ((y & ~w).bit_count() == p and feasible[y & ~w])
                        for w in cap)
                    assert not test or feasible[y]
                    if not r:
                        assert test == feasible[y]
                    stats["clip_check"] += 1
                if lifted:
                    active.add((p, y))
    if not sample:
        for y in range(u+1):
            weight = y.bit_count()
            for a in range(m+1):
                band = weight > a+d or any((p, y) in active for p in range(a, a+d+1))
                assert band == (weight > a+d or (weight >= a and feasible[y]))
                stats["bands"] += 1
    return stats


def excess_example():
    # Six distinct affine labels over order 11. Every row has a collision.
    q, d = 11, 5
    slopes = [0, 1, 2, 3, 4, 7]
    assert {(-i-j) % q for i, j in combinations(slopes, 2)} == set(range(q))
    # p=1, Y is all six bits. Reserve one quota at a collision on each row.
    cells = []
    for x in range(q):
        obs = Counter((j*x+j*j) % q for j in slopes)
        pick = min(i for i in obs if obs[i] > 1)
        assert all(a-int(i == pick) > 0 for i, a in obs.items())
        cells.append(pick)
    assert all(any((j*x+j*j) % q != cells[x] for x in range(q)) for j in slopes)
    assert d < len(slopes) < 2*d
    print("every present bit ambiguous", len(slopes), "surplus", d)


if __name__ == "__main__":
    excess_example()
    print(controls(7, 3, 1, 4, 0, True))
    print(controls(11, 5, 2, 5, 240, True))
