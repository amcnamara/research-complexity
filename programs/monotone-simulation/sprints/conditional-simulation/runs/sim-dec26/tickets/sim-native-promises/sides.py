"""Independent finite counts for the complete bipartite placement test."""
from itertools import combinations
from math import comb


def required(v, s):
    if s == 1:
        return comb(v, 2)
    if s == v - 1:
        return s
    return comb(v - s + 1, 2) + v - 1


def construction(v, s):
    """Sites on opposite sides have separate namespaces."""
    t = required(v, s)
    n = comb(v, 2)
    left = [set(range(v)) for _ in range(s)]
    right = [set(range(v)) for _ in range(t)]
    links = {}
    next_private = 0 if s == 1 else v - 1
    colors = s if s == v - 1 else s - 1
    for i, j in combinations(range(v), 2):
        if i < colors:
            p, q = i, j - 1
        else:
            p, q = colors, next_private
            next_private += 1
        assert (p, q) not in links
        links[p, q] = {i, j}
        left[p] &= links[p, q]
        right[q] &= links[p, q]
    assert len(links) == n and next_private == t
    for (p, q), label in links.items():
        assert left[p] | right[q] == label


def lower_relaxation(v, s):
    # Assume t is strictly below the claimed bound, in particular t < n.
    # Count all possible cardinalities and overlaps of the two sets of
    # singleton common labels. Give every other edge a private site on
    # either side, allowing endpoints to be reused beyond what is legal.
    n = comb(v, 2)
    checks = 0
    for a in range(s + 1):
        # The first side needs a blank. Without one, all these pairs
        # avoiding its colors would have to use private first sites.
        assert comb(v - a, 2) > s - a
        if a == s:
            continue
        for b in range(v + 1):
            # With no second-side color and no blank, every second site
            # would have to be private and t would be at least n.
            right_reserved = max(b, 1)
            for overlap in range(max(0, a+b-v), min(a, b) + 1):
                # Ordered cross pairs less loops and repeated reversals.
                both_colored = a*b - overlap - comb(overlap, 2)
                need_private = n - both_colored
                right_private = max(0, need_private - (s-a-1))
                assert right_reserved + right_private >= required(v, s)
                checks += 1
    return checks


def asymptotic_examples():
    for v in range(24, 10_001):
        s = v//3
        t = comb(v-s, 2) - 1
        assert s+t <= 512*v*v and t < required(v, s)
        # Integer form of the continuous maximum and its nonnegative gap.
        assert 4*v**3 - 27*s*(v-s)**2 == (3*s-v)**2 * (4*v-3*s)
        assert 64*(37*v+6*comb(v, 2)) <= 512*v*v
        # At the improved irregular schedule lower bound V >= 4096 v^(3/2).
        assert (64*37*v*512)**2 <= (512-3*64)**2 * 4096**2 * v**3


if __name__ == "__main__":
    examples = patterns = 0
    for v in range(4, 65):
        for s in range(1, v):
            construction(v, s)
            examples += 1
            if s <= v-2:
                patterns += lower_relaxation(v, s)
    asymptotic_examples()
    print("constructions", examples, "relaxed color counts", patterns)
    print("cubic and padding inequalities checked for v=24..10000")
