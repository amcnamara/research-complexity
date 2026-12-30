"""Small exact tests for adjacent.md, with integer gradients and labels."""
from functools import cache
from itertools import combinations, product
from math import comb


def adjoint(coeff, mask):
    d = len(mask)
    delta = [0] * d
    for i in reversed(range(d)):
        delta[i] = mask[i] * (coeff[i][0] + sum(
            coeff[k][i + 1] * delta[k] for k in range(i + 1, d)))
    return tuple(delta)


def test_minimal(d):
    """All {-1,0,1} downstream weights up to four independent raw rows."""
    tested = simple = 0
    words = list(product((0, 1), repeat=d))
    for data in product((-1, 0, 1), repeat=d * (d + 1) // 2):
        values = iter(data)
        coeff = [tuple(next(values) for _ in range(i + 1)) for i in range(d)]
        grads = {w: adjoint(coeff, w) for w in words}
        nodes = set(grads.values())
        tested += 1
        if len(nodes) != d + 1 or not all(any(v[i] for v in nodes) for i in range(d)):
            continue
        simple += 1
        classes = {frozenset(nodes): None}
        cuts = {}
        for i in reversed(range(d)):
            splits = [c for c in classes if len({v[i] for v in c}) > 1]
            assert len(splits) == 1
            cluster, = splits
            parent = classes.pop(cluster)
            if parent is not None:
                assert coeff[parent][i + 1] != 0
            a, b = (frozenset(v for v in cluster if bool(v[i]) == flag)
                    for flag in (False, True))
            classes[a] = classes[b] = i
            cuts[i] = {frozenset((x, y)) for x in a for y in b}
        assert sum(map(len, cuts.values())) == comb(d + 1, 2)
        for i, cut in cuts.items():
            observed = set()
            for w in words:
                u = w[:i] + (1 - w[i],) + w[i + 1:]
                if grads[w] != grads[u]:
                    observed.add(frozenset((grads[w], grads[u])))
            assert observed == cut
    return tested, simple


@cache
def peak(m, depth):
    if m == 1:
        return 0
    if m > 2**depth:
        return m*m + 10**10
    return min(max(u*(m-u), peak(u, depth-1), peak(m-u, depth-1))
               for u in range(1, m//2+1))


def trees():
    count = 0
    for m in range(2, 65):
        for h in range((m - 1).bit_length(), m):
            k = h - (m - 1).bit_length() + 1
            v = peak(m, h)
            assert 8*(k+1)*v >= m*m and m-1 <= v <= m*((m+k-1)//k)
            count += 1
    return count


def switch():
    """Double the output to avoid floating point division."""
    count = 0
    for a, b, c in product(range(-8, 9), repeat=3):
        s, t = 2*(a-b), a-c
        g = max(0, min(s, t))
        assert max(2*b+g, 2*c+2*g) == 2*max(a, b, c)
        if a == b > c:
            assert s < t and g == 0 and 2*b+g > 2*c+2*g
        if a == c > b:
            assert s > t and g == 0 and 2*b+g < 2*c+2*g
        count += 1
    return count


if __name__ == "__main__":
    for d in range(1, 5):
        print("dimension, all, full simplex slope sets", d, *test_minimal(d))
    print("tree size-depth checks", trees())
    print("three scores", switch())
