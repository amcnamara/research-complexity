"""Exact controls for one conditional state, using label 0 as the conditioning label."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial


def rank(rows, prime=1009):
    """A lower bound on rational rank by reducing integer rows modulo a prime."""
    pivots = {}
    for row in rows:
        for j in range(len(row)):
            x = row[j]
            if x % prime == 0:
                continue
            if j not in pivots:
                inv = pow(x, -1, prime)
                pivots[j] = [z * inv % prime for z in row]
                break
            row = [(z - x * w) % prime for z, w in zip(row, pivots[j])]
    return len(pivots)


def law(r, s):
    # Each block is a joint event (condition on label 0, total hits).
    p = F(3, r)
    q = F(r - 2, r - 1)
    both = p * q
    masses = {(True, 2): both, (True, 1): p - both,
              (False, 2): F(1, 2) - both, (False, 1): F(1, 2) - p + both}
    groups = {key: [] for key in masses}
    for t in combinations(range(r), 3):
        key = (0 in t, len(s.intersection(t)))
        if key in groups:
            groups[key].append(t)
    assert all(groups.values())
    w = {t: masses[key] / len(group) for key, group in groups.items() for t in group}
    assert sum(w.values()) == 1 and min(w.values()) >= F(1, r**5)
    return w


def control(r):
    m = r // 2
    rare = range(r)
    others = range(1, r)
    s = set(range(m))
    w = law(r, s)
    edges = list(combinations(rare, 2))
    z = dict.fromkeys(edges, F(0))
    for t, a in w.items():
        for e in combinations(t, 2):
            z[e] += a
    assert all(sum(x for e, x in z.items() if i in e) == F(6, r) for i in rare)
    assert all(z[0, j] == F(6, r * (r - 1)) for j in others)
    # Complete uniformly and independently outside the rare block.
    high = range(r, 3 * r)
    h = [F(3, r)] * r + [F(r - 3, 2 * r)] * (2 * r)
    z.update({(j, a): h[j] * h[a] for j in rare for a in high})
    z.update({e: F(comb(r - 3, 2), comb(2 * r, 2)) for e in combinations(high, 2)})
    assert all(sum(x for e, x in z.items() if j in e) == (r - 1)*h[j] for j in range(3*r))
    d = comb(3*r, 2)
    scale = (1 << (r**3)) * factorial(4*r)**10
    assert scale.bit_length() + 1 <= d**3 // 4  # J >= d^2/4
    assert all((a*scale).denominator == 1 for a in w.values())
    assert len(z) == d and min(z.values()) > 0
    assert all((a*scale).denominator == 1 for a in z.values())
    assert comb(r-1, 3)*factorial(r)*2**r*r**5 < 2**(r**3)

    def loss(labels, pairs):
        return 1 - sum(h[i] for i in labels) + sum(pairs[e] for e in combinations(sorted(labels), 2))

    assert loss(s, z) == 0
    for b in (16, 64, r**3):
        step = F(1, 2**b)
        bad = z.copy()
        for j, k in ((1, 2), (m, m+1)):
            bad[j, k] -= step
        for j, k in ((1, m), (2, m+1)):
            bad[j, k] += step
        assert min(bad.values()) > 0 and loss(s, bad) == -step
        assert (step * scale).denominator == 1
        assert all(sum(bad[e]-z[e] for e in edges if j in e) == 0 for j in rare)

    pairs = list(combinations(others, 2))
    triples = [t for t in w if 0 not in t]
    assert rank([[int(j in t and k in t) for j, k in pairs] for t in triples]) == len(pairs)-1
    assert rank([[int(j in t) for j in others] for t in triples]) == r-1
    child = {t[1:]: a / h[0] for t, a in w.items() if 0 in t}
    assert sum(child.values()) == 1
    assert all(sum(a for e, a in child.items() if j in e) == F(2, r-1) for j in others)
    assert all(not set(e) <= s for e in child)
    count = 0
    for u in combinations(others, m-1):
        selected = {0, *u}
        assert (loss(selected, z) == 0) == (selected == s)
        count += 1
    for u in combinations(others, m):
        mass = sum(child.get(e, 0) for e in combinations(u, 2))
        assert mass >= F(1, r-1)
    return count


if __name__ == '__main__':
    assert rank([[1, 1], [2, 2]]) == 1
    assert rank([[1, 1], [1, 0]]) == 2
    sizes = (8, 10, 12, 14, 16)
    print('Tight centers up to relabeling, matrix pairs and true conditioning checks', len(sizes))
    print('Half-sets tested for distinct losses', sum(map(control, sizes)))
    print('Strict negative swaps', 3*len(sizes))
