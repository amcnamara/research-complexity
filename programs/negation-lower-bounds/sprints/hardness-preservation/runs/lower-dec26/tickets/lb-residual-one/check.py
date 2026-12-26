"""Finite checks only. Enumerate tiny supports and test the arithmetic of the hand proofs."""

from itertools import combinations, permutations, product
from math import comb

def minimal(sets):
    return {s for s in sets if not any(t < s for t in sets)}


def selectors(bad=None):
    # Two coordinates and two panels on one fixed AND constraint.
    # The verifier is shared, the panel choice is made only at a one.
    # Look at all assignments of selector, display parts and gate part.
    pairs = list(product(range(2), repeat=2))
    supports = set()
    for i, j0, j1, row in product(range(2), (None, 0, 1), (None, 0, 1), pairs):
        if row != (1, 1):
            continue
        if any((t is not None) != bool(bit) for t, bit in zip([j0, j1], row)):
            if bad != "display":
                continue
        if j0 is not None and j1 is not None and j0 != j1 and bad != "panel":
            continue
        supports.add(frozenset((i, t, s) for s, t in enumerate([j0, j1]) if t is not None))
    return minimal(supports)


def graphs():
    goal = {frozenset(((i, j, 0), (i, j, 1))) for i, j in product(range(2), repeat=2)}
    assert selectors() == goal
    assert len(selectors("panel") - goal) == 4
    assert selectors("display") == {frozenset()}
    # Inspect all actual vertex subsets of threshold size for both parities.
    # Core = 2 selectors, 2 parts with 3 options each, and 1 accepting row.
    # The spare component is maximally filled.
    checked = 0
    for w in (16, 17):
        threshold = (w + 1) // 2
        fill = threshold - 4
        spare = w - (9 + fill)
        assert spare == w // 5
        supports = set()
        for vertices in combinations(range(w), threshold):
            checked += 1
            if vertices[-1] >= w - spare:
                continue  # the spare component is disjoint and too small
            chosen = [v for v in vertices if v < 2]
            if len(chosen) > 1 or any(
                sum(base <= v < base + 3 for v in vertices) > 1 for base in (2, 5)
            ):
                continue
            assert len(chosen) == 1 and 8 in vertices
            if 2 in vertices or 5 in vertices:
                continue  # display disagrees with accepting constraint
            j0 = next(v - 3 for v in vertices if v in (3, 4))
            j1 = next(v - 6 for v in vertices if v in (6, 7))
            if j0 != j1:
                continue
            supports.add(frozenset(((chosen[0], j0, 0), (chosen[0], j1, 1))))
        assert supports == goal
    return checked


def propagate(leaves):
    """A depth-two majority tree with seven leaves, including both levels of fresh tests."""
    def node(left, right, fresh):
        truth, score = map(sum, zip(left, right, fresh))
        return int(truth >= 2), max(0, score - 1)
    return node(node(*leaves[:3]), node(*leaves[3:6]), leaves[6])


def charges():
    # Leaf symbols: fixed off, high-but-false, true, or one of three sources.
    count = joint = 0
    for labels in product(range(6), repeat=7):
        def run(selected):
            states = ((0, 0), (0, 1), (1, 1)) + tuple((int(i in selected),) * 2 for i in range(3))
            return propagate([states[x] for x in labels])

        truth, base = run(())
        count += 1
        assert truth <= base <= 4
        if truth:
            continue
        rising = [i for i in range(3) if run((i,))[0]]
        for bits in product((False, True), repeat=len(rising)):
            take = {i for i, keep in zip(rising, bits) if keep}
            score = run(take)[1]
            assert len(take) <= score - base <= sum(x - 3 in take for x in labels)
            joint += 1
    # Let the same leaf activate on two different isolations. One unit can be reused.
    assert propagate([(1, 1), (0, 0), (1, 1)] + [(0, 0)] * 3 + [(1, 1)]) == (1, 1)
    # Two sources can also drive one prefilled false leaf, spending no additional score.
    assert propagate([(0, 1), (0, 0), (1, 1)] + [(0, 0)] * 3 + [(1, 1)]) == (0, 1)
    return count, joint


def ordered():
    # Check the cyclic balancing including wraps, partial cycles and both parities.
    count = 0
    for m in range(2, 30):
        for k in range(1, m):
            for b in (3, 9, 32, 71):
                masks = [{(i*k + x) % m for x in range(1, k+1)} for i in range(b)]
                bound = (b*k + m-1) // m
                assert max(sum(j in s for s in masks) for j in range(m)) == bound
                for pair in combinations(range(m), 2):
                    assert sum(not s.isdisjoint(pair) for s in masks) <= 2 * bound
                    count += 1
    return count


def ranks():
    count = crossed = 0
    # Exhaust all small monotone graph-count thresholds and all weight endpoints.
    for d in (2, 4, 8, 16, 32, 64, 128):
        u = next(t for t in range(1, d+1) if t*t >= d)
        q = 37
        p = q*(d//2 + u)
        for s in range(2*d+1):
            for edges in range(q+1):
                w = q*s + u*edges
                a = int(w >= 2*p)
                b = int(w >= 3*p or (not a and w >= p))
                assert 2*a+b == w//p < 4
                count += 1
        for f in range(d//2 + 2*u + 11, 2*d+1):
            for base in range(2*d-f+1):
                low, high = q*(base+7+u), q*(base+f-1)
                assert low//p < high//p < 4
                crossed += 1
    return count, crossed


def edge_pairs():
    # One designated edge per label on two selectors and two panels.
    # Verify the two endpoints are retained, siblings deleted and every cross hit.
    idx = list(product(range(2), repeat=3))
    edges = {(i, panel, bit): {i, 3+3*bit+panel} for i, panel, bit in idx}
    count = 0
    for w in (16, 17):
        full = set(range(w))
        k = (w+1)//2
        pairs = []
        for key, e in edges.items():
            i, j, s = key
            clique = {i, 3+j, 6+j, 8} | set(range(9, 9+k-4))
            assert len(clique) == k and e <= clique
            clique.remove(3 + 3*(1-s) + j)
            other = full - clique
            assert len(other) == w-k+1 and not (e & other)
            assert all(ee & other for kk, ee in edges.items() if kk != key)
            pairs.append((e, other))
            count += 1
        assert len(pairs) <= comb(w-k+3, 2)
    return count


def affine():
    # Every nonzero scalar gives a permutation fixing the chosen origin.
    # Translate the origin back to zero before counting intersections.
    count = 0
    for m in (3, 5, 7, 11, 13, 17, 19, 23):
        for size in range(1, min(4, m-1) + 1):
            for t in combinations(range(1, m), size):
                used = set()
                picked = 0
                for scalar in range(1, m):
                    mask = {(v * scalar) % m for v in t}
                    assert len(mask) == size and 0 not in mask
                    if used.isdisjoint(mask):
                        used.update(mask)
                        picked += 1
                assert picked * size**2 >= m - 1
                count += 1
    return count


def invisible():
    # All pairs of AND/OR tests over four coordinates, including identical
    # inputs. Keep the other inputs fixed when a coordinate changes.
    bits = (1, 2, 4, 8)
    gates = [(mask, is_and) for mask in range(1, 16)
             for is_and in (False, True) if is_and or mask not in bits]

    def apply(gate, value):
        mask, is_and = gate
        return (value & mask == mask) if is_and else bool(value & mask)

    chains = invisible_steps = thin_checks = 0
    for first, second in product(gates, repeat=2):
        pair = first, second
        for perm in permutations(bits):
            earlier = 0
            hidden = 0
            for coord in perm:
                if all(apply(gate, earlier) == apply(gate, earlier | coord) for gate in pair):
                    hidden += 1
                    # Retain each earlier bit with probability one half.
                    # Check the product inequality exactly by integer counts.
                    denominator = 1 << earlier.bit_count()
                    good = sum(
                        all(apply(gate, sub) == apply(gate, sub | coord) for gate in pair)
                        for sub in range(16) if (sub & earlier) == sub
                    )
                    num = den = 1
                    for mask, is_and in pair:
                        if mask & coord and not is_and:
                            h = (mask & earlier).bit_count()
                            assert h >= 1
                            num *= 2**h - 1
                            den *= 2**h
                    assert 0 < num * denominator <= den * good
                    thin_checks += 1
                earlier |= coord
            assert hidden >= len(bits) - len(pair)
            chains += 1
            invisible_steps += hidden
    return chains, invisible_steps, thin_checks


def clipping():
    # Any legal table on a fixed input; no monotonicity in b or the
    # continuation is needed to check the universal recovery truth table.
    tested = 0
    for a, b0, b1, win in product(range(2), repeat=4):
        target = 2*a + (b0, b1)[1-a]
        for table in product(range(2), repeat=4):
            if table[3-target] != win:
                continue
            for i in range(4):
                if i > target or (target > i and not win):
                    continue
                z, other = divmod(3-i, 2)
                assert (table[3-i] or (a and z) or ((b0, b1)[z] and other)) == win
                tested += 1
    return tested


def main():
    print("selector subsets", graphs())
    print("tree labelings and subset tests", charges())
    print("balanced pairs", ordered())
    print("transcripts and crossings", ranks())
    print("set pairs", edge_pairs())
    print("affine pattern sets", affine())
    print("mixed chains, missed steps and thinnings", invisible())
    print("one-call truth rows", clipping())


if __name__ == "__main__":
    main()
