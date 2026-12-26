"""Finite adverse checks of shrinkage and negative paths. Use python3 -B."""
from collections import Counter
from itertools import combinations, product


def cube(m):
    return range(1 << m)


def subset(a, b):
    return a & b == a


def shrinkage():
    # All nonempty families of singles and pairs. Include duplicate labels
    # with nonuniform total weight, then charge them together by witness.
    available = [x for x in cube(4) if 1 <= x.bit_count() <= 2]
    seen = Counter()
    for bits in range(1, 1 << len(available)):
        support = [w for i, w in enumerate(available) if bits >> i & 1]
        labels = [w for w in support for _ in range(1 + w % 3)]
        n = len(labels)
        width = max(w.bit_count() for w in support)
        R = max(r for r in range(1, 5)
                if all(r**s.bit_count() * sum(subset(s, w) for w in labels) <= n
                       for s in cube(4)))
        seen["families"] += 1
        seen["spread_at_least_two"] += R >= 2
        blocked = Counter()
        pairs = {}
        for x, w in product(cube(4), labels):
            if w.bit_count() < width:
                continue
            if any(subset(b, x | (w ^ (1 << i))) for b in support
                   for i in range(4) if w >> i & 1):
                continue
            z = x | w
            assert not x & w
            assert pairs.setdefault(z, (x, w)) == (x, w)
            blocked[z] += 1
        seen["unions"] += len(pairs)
        seen["multiple_labels"] += sum(t > 1 for t in blocked.values())
        for a, b in [(1, 3), (2, 1)]:
            weights = [a**x.bit_count() * b**(4 - x.bit_count()) for x in cube(4)]
            cost = 0
            for z, (x, w) in pairs.items():
                term = (R*a)**width * weights[x] * blocked[z]
                assert term <= b**width * weights[z] * n
                cost += term
            assert cost <= b**width * (a + b)**4 * n
    return dict(seen)


def predicate(m, k, c):
    images = []
    for coeffs in product(range(m), repeat=c):
        values = {sum(a*pow(i, j, m) for j, a in enumerate(coeffs)) % m
                  for i in range(1, k + 1)}
        images.append(sum(1 << v for v in values))
    for j in range(c + 1):
        for subset_indices in combinations(range(m), j):
            s = sum(1 << i for i in subset_indices)
            assert m**j * sum(subset(s, y) for y in images) <= k**j * len(images)
    valid = {y for y in images if 2*y.bit_count() >= k}
    assert 0 < len(valid) < len(images)
    return [int(any(subset(y, x) for y in valid)) for x in cube(m)]


def tiny_ranks():
    # All normalized monotone integer ranks on three inputs, max at most 3.
    for v in product(range(4), repeat=7):
        r = (0,) + v
        if all(r[x] <= r[x | (1 << i)] for x in cube(3) for i in range(3)):
            yield r


def controls(h):
    # Cancellation removes h from all odd cuts. The other controls
    # include gaps in the image and ranks that saturate early.
    for scale in (1, 2, 4):
        yield [scale*x.bit_count() - h[x] for x in cube(7)]
        for cap in (0, 1, 3, 7):
            yield [min(cap, scale*x.bit_count()) for x in cube(7)]


def paths(m, k, c, rounds):
    h = predicate(m, k, c)
    sample_ranks = tiny_ranks() if m == 3 else controls(h)
    counts = Counter()
    # Union of two masks with probability 1/5 each has density 9/25.
    weights = [9**x.bit_count() * 16**(m - x.bit_count()) for x in cube(m)]
    total = 25**m
    assert sum(weights) == total
    for r in sample_ranks:
        assert r[0] == 0
        cuts = [[2*r[x] + h[x] >= 2*i + 1 for x in cube(m)] for i in range(r[-1]+1)]
        assert all(sum(g[x] for g in cuts) == r[x]+h[x] for x in cube(m))
        failure = []
        for x in cube(m):
            g = cuts[r[x]]
            assert all(r[x | y] >= r[x] and g[x | y] >= h[y] for y in cube(m))
            assert all(g[x | y] == (h[x | y] or r[x | y] > r[x]) for y in cube(m))
            failure.append(sum(weights[y] for y in cube(m) if not g[x | y]))
            counts["top_negative"] += r[x] == r[-1] and not h[x]
        lost = final_yes = useful = 0
        for masks in product(cube(m), repeat=rounds):
            x = misses = 0
            weight = 1
            for y in masks:
                new = x | y
                misses += not cuts[r[x]][new]
                weight *= weights[y]
                x = new
            lost += weight * misses
            final_yes += weight * h[x]
            if not h[x]:
                assert rounds - misses <= r[x]
                if 2*misses < rounds:
                    useful += weight
                    assert 2*r[-1] > rounds
        all_paths = total**rounds
        assert lost <= rounds * max(failure) * total**(rounds-1)
        assert rounds * (all_paths - final_yes - useful) <= 2 * lost
        # Tiny examples need not have the uniform asymptotic error bound.
        if m == 3:
            assert 25 * failure[3] == 16 * total
        if rounds * (all_paths - final_yes) > 2 * lost:
            counts["positive_lower_bound"] += 1
            assert useful > 0
        counts["ranks"] += 1
        counts["paths"] += (1 << m)**rounds
    assert counts["top_negative"]
    if rounds == 2:
        assert counts["positive_lower_bound"]
    elif m == 3 and rounds == 3:
        assert counts["positive_lower_bound"] == 0
    return dict(counts)


if __name__ == "__main__":
    print("shrinkage", shrinkage())
    print("field 3 two rounds", paths(3, 3, 2, 2))
    print("field 3 three rounds", paths(3, 3, 2, 3))
    print("field 7", paths(7, 5, 3, 2))
