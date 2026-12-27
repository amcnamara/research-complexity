"""Finite consistency checks for the two hand arguments, standard library only."""

from collections import defaultdict
from fractions import Fraction
from itertools import product


def reads(events, lo, hi, forget=False):
    memory = {}
    for cell, seen, put in events:
        if lo <= cell < hi:
            if memory.get(cell, 0) != seen:
                return False
            memory[cell] = put
        elif forget:
            memory.clear()
    return True


def tapes():
    # Small pieces force exits and re-entry without a large proof.
    positions = [0, 1, 2, 3, 2, 1]
    values = list(product(range(2), repeat=2))
    total = 0
    for pairs in product(values, repeat=len(positions)):
        events = [(i, a, b) for i, (a, b) in zip(positions, pairs)]
        whole = reads(events, 0, 4)
        parts = all(reads(events, j, j+2) for j in (0, 2))
        assert whole == parts
        total += 1
    bad = [(0, 0, 1), (1, 0, 0), (0, 0, 0)]
    assert not reads(bad, 0, 2)
    assert all(reads(bad, j, j+1, forget=True) for j in range(2))
    # A single nondeterministic choice must determine both writes.
    assert all(any(guess == seen for guess in (0, 1)) for seen in (0, 1))
    assert not any((guess, guess) == (0, 1) for guess in (0, 1))
    # A turn between complementary unit clauses cannot reset a variable.
    assert not any(bit and not bit for bit in (0, 1))
    assert any(a and not b for a, b in product(range(2), repeat=2))
    # Left marker 0, three symbols, right marker 4. Last return is partial.
    path = [0, 1, 1, 2, 3, 4, 3, 2]
    counts = [sum(min(x, y) == j and x != y for x, y in zip(path, path[1:]))
              for j in range(4)]
    assert counts == [1, 1, 2, 2]
    # A right mover at 1000 visits 1001 cells, L(1000)^3 = 1000.
    # Applying a later unary cap, or missing the final move, accepts wrongly.
    L = lambda t: (t + 1).bit_length()
    assert L(0)**3 == 1 and reads([], 0, 1)
    assert 1000 == L(1000)**3 < 1001 <= L(1023)**3
    for t in range(16384):
        l = L(t)
        scans = (l + 1)//2
        assert (l**3 - 1)//(2*l*l) < scans and 2*scans-1 <= l
    return total


def conditional_laws():
    # Non-nested, unequal blocks. Members index original paths.
    groups = [((0, 2, 3), (1, 5), (4,)),
              ((1, 2, 4, 5), (0, 3)),
              ((0, 4), (1, 2, 3), (5,)),
              ((0, 1, 5), (2, 3, 4))]
    B = [{i: block for block in cut for i in block} for cut in groups]
    S = range(6)
    n = len(B) + 1
    law = {}
    for xs in product(S, repeat=n):
        mass = Fraction(1, len(S))
        reverse = mass
        for block, x, y in zip(B, xs, xs[1:]):
            mass *= Fraction(y in block[x], len(block[x]))
            reverse *= Fraction(x in block[y], len(block[y]))
        assert mass == reverse
        if mass:
            law[xs] = mass
    assert sum(law.values()) == 1
    for i in range(n):
        for x in S:
            assert sum(p for xs, p in law.items() if xs[i] == x) == Fraction(1, len(S))
    tests = 0
    for c in range(1, n):
        for left_known in (True, False):
            joint = defaultdict(lambda: defaultdict(Fraction))
            for xs, p in law.items():
                known, adj = (xs[:c], xs[c]) if left_known else (xs[c:], xs[c-1])
                joint[known][adj] += p
            for known, dist in joint.items():
                block = B[c-1][known[-1 if left_known else 0]]
                assert set(dist) == set(block)
                assert all(q == sum(dist.values())/len(block) for q in dist.values())
                tests += 1
    return len(law), tests


def good(vectors, fixed, probes, both=True, adjacent=False):
    for i, selected in enumerate(vectors):
        for j, (sign, endpoints) in enumerate(probes):
            if i == j or (not both and not sign) or (adjacent and abs(i-j) != 1):
                continue
            if (selected & endpoints) - fixed[i + (i < j)]:
                return False
    return True


def signs():
    # Both original probes agree with their own vectors. They conflict on
    # the recombined path, despite an intervening step with no endpoints.
    x, y = {0, 1, 2}, {3, 4, 2}
    fixed = [set(), {2}, {2}, set()]
    probes = [(True, {0, 1}), (False, set()), (False, {0, 1})]
    for xs, ps in [([x, y, y], probes), ([y, y, x], probes[::-1])]:
        assert all((edge <= v) == sign for v, (sign, edge) in zip(xs, ps) if edge)
        assert good(xs, fixed, ps, both=False) and good(xs, fixed, ps, adjacent=True)
        assert not good(xs, fixed, ps)
    # No local selection requirement on a non-probed middle step is enough
    # to compensate for forgetting an endpoint across the second cut.
    assert not good([x, x, y], [set(), x, {2}, set()], probes)


if __name__ == "__main__":
    print("projected tapes", tapes())
    print("supported paths and conditional laws", *conditional_laws())
    signs()
    print("signed probes in both orders passed")
