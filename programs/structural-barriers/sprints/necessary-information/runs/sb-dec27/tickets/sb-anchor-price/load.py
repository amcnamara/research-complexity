"""Exact checks for the weighted question bound. Standard library only."""
from fractions import Fraction as F
from itertools import combinations, permutations, product


def subsets(n):
    for a in range(1 << n):
        yield tuple(i for i in range(n) if a & (1 << i))


def rounding():
    checks = 0
    for numerator in product(range(1, 5), repeat=4):
        weights = [F(x, 3) for x in numerator]
        w = sum(weights)
        draws = -(-8*w // 1)
        size = 1
        while size < 8*w*len(weights):
            size *= 2
        counts = [x*size//w for x in weights]
        counts[0] += size-sum(counts)
        assert sum(counts) == size
        for positions in subsets(len(weights)):
            mass = sum((weights[i] for i in positions), F(0))
            prob = F(sum(counts[i] for i in positions), size)
            assert abs(prob-mass/w) <= 1/(8*w)
            assert draws*prob <= 11*max(1, mass)
            if mass >= 1:
                assert prob >= 7/(8*w)
                assert (1-prob)**draws < F(1, 100)
            checks += 1
    return checks


def filters():
    checks = misses = 0
    for t in (1, 2):
        bins = 2*t
        maps = list(product(range(bins), repeat=3))
        for marked in subsets(3):
            if len(marked) > t:
                continue
            for right in subsets(3):
                exact = any(i in marked for i in right)
                wrong = 0
                for f, g in product(maps, repeat=2):
                    a = {f[i] for i in marked}
                    b = {g[i] for i in marked}
                    result = any(f[i] in a and g[i] in b for i in right)
                    assert not exact or result
                    wrong += result != exact
                    checks += 1
                assert 4*wrong <= len(right)*len(maps)**2
                misses += wrong
    return checks, misses


def selections():
    # For each question, split unused points into disjoint fillers.
    total = 0
    for h in range(1, 13):
        for m in range(1, 13):
            n = 4*h*m
            for k in range(1, m+1):
                z = set(range(k))
                rest = iter(range(k, n))
                rows = [{j} | {next(rest) for _ in range(h-1)} for j in z]
                assert len(set.union(*rows)) == h*k
                assert all(len(row) == h and len(row & z) == 1 for row in rows)
                total += 1
    return total


def saturation():
    # Reduce the array to the incidence relation of all h-sets and questions.
    # Four points, h=k=2. Enumerate every nonempty complete rectangle.
    points = range(4)
    words = [frozenset(x) for x in combinations(points, 2)]
    questions = [frozenset(x) for x in subsets(4) if 1 <= len(x) <= 2]
    cycles = [[(frozenset((p[i], p[(i+1) % 4])), frozenset((p[i],)))
               for i in points] for p in permutations(points)]
    complete = admissible = 0
    for labels in subsets(len(words)):
        if not labels:
            continue
        left = {words[j] for j in labels}
        pool = [q for q in questions if all(q & w for w in left)]
        for support in subsets(len(pool)):
            if not support:
                continue
            right = {pool[j] for j in support}
            complete += 1
            if not all(any(w in left and q in right for w, q in cycle)
                       for cycle in cycles):
                continue
            admissible += 1
            singletons = [next(iter(q)) for q in right if len(q) == 1]
            assert len(singletons) == 1
            i = singletons[0]
            assert left == {w for w in words if i in w}
            assert all(i in q for q in right)
            for q in questions:
                if i in q:
                    assert any(w & q == {i} for w in left)
    return complete, admissible


if __name__ == "__main__":
    print("weight and subset pairs", rounding())
    print("filter cases, extra hits", *filters())
    print("disjoint selections", selections())
    print("complete rectangles, passing all cyclic tests", *saturation())
