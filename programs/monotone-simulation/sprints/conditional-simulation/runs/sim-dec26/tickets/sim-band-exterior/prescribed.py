"""Truth table checks for the two orbit masks and the reassigned thresholds."""
from itertools import combinations, product
from math import comb


def motifs():
    sparse = spanning = 0
    # Graphs through W+1 edges on six vertices and
    # the W and W+1 levels at v=8. Compare to explicit fixed clique terms.
    for v, slack in ((6, 1), (8, 1)):
        b = (v+1)//2
        w = comb(b, 2)
        edges = list(combinations(range(v), 2))
        terms = [sum(1 << i for i, (a, c) in enumerate(edges) if a in s and c in s)
                 for s in combinations(range(v), b)]
        for k in range(0 if v == 6 else w, w+slack+1):
            for word in combinations(range(len(edges)), k):
                deg = [0]*v
                mask = 0
                for i in word:
                    a, c = edges[i]
                    deg[a] += 1
                    deg[c] += 1
                    mask |= 1 << i
                if k <= w:
                    assert (sum(x >= b-1 for x in deg) >= b) == any(
                        t & mask == t for t in terms)
                    sparse += 1
                if min(deg):
                    assert not any(t & mask == t for t in terms)
                    spanning += 1
    return sparse, spanning


def reset():
    checked = 0
    for m in range(1, 13):
        for r, t, yes, low, high in product(range(m+1), range(1, 2*m+2), (0, 1),
                                             (0, 1), (0, 1)):
            if high and (low or yes):
                continue
            value = (high and t <= 2*m) or (t <= 2*r+yes and (not low or t <= yes))
            new = 0 if low else m if high else r
            assert value == (t <= 2*new+yes)
            checked += 1
    return checked


if __name__ == "__main__":
    print("sparse and spanning", motifs())
    print("score resets", reset())
