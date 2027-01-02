"""Independent checks of the two transition spaces and original word restrictions."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

from groups import literal, norm, pairs, plus, read


def raw(m):
    """Rank lower certificate over a finite field for integral incidence vectors."""
    r, t = 2*m, m+1
    labels = range(3*r)
    a = list(range(t))
    ends = list(range(t, t+2*m))
    fill = list(range(t+2*m, 3*r))
    edges = list(pairs(3*r))
    index = {p: k for k, p in enumerate(edges)}
    dim = len(edges)-(1+m+m*(m-1)//2)
    rng = Random(410+m)
    pivots = {}
    patterns = [(i,) for i in a]+list(combinations(a, 2))+list(product(a, ends))
    for i in range(m):
        pair = (t+2*i, t+2*i+1)
        patterns.extend([pair]+[pair+(j,) for j in [*a, *ends] if j not in pair])
    # Each listed nonfiller support is tight for every filler completion.
    for bits in product((0, 1), repeat=m):
        word = set(a+[t+2*i+b for i, b in enumerate(bits)])
        assert all(len(set(p) & word) in (1, 2) for p in patterns)
    field = 101
    for _ in range(12):
        rng.shuffle(patterns)
        for p in patterns:
            mask = sorted([*p, *rng.sample(fill, r-len(p))])
            assert len(mask) == r and mask[-1] in labels
            row = [0]*len(edges)
            for e in combinations(mask, 2):
                row[index[e]] = 1
            for j in range(len(edges)):
                u = row[j] % field
                if u == 0:
                    continue
                if j not in pivots:
                    mult = pow(u, -1, field)
                    pivots[j] = [(k, (row[k]*mult) % field)
                                 for k in range(j+1, len(row)) if row[k] % field]
                    break
                for k, b in pivots[j]:
                    row[k] -= u*b
        if len(pivots) == dim:
            return dim
    raise AssertionError((m, len(pivots), dim))


def link(p, drops):
    q = {}
    for I, value in p.items():
        key = []
        for i in I:
            j, s = drops.get(i, (i, 1))
            key.append(j)
            value *= s
        if len(key) == 2 and key[0] == key[1]:
            key = []
        key = tuple(sorted(key))
        q[key] = q.get(key, 0)+value
    return q


def transition(p, drops, c, phase):
    n = 6
    assert all(j not in drops for j, _ in drops.values())
    b = min(c, 3*phase, 3*(c-phase))
    z = min(c, max(0, 3*phase-c))
    # V is formed from the stage input, before the extra terms.
    v = {key: min(n*n*z, max(-n*n*z, value)) for key, value in p.items()}
    E = {}
    for i, (j, sign) in drops.items():
        E = plus(E, {(): 1, tuple(sorted((i, j))): -sign})
    out = plus(plus(plus(p, E, 2*n*n*b), v, -1), link(v, drops))
    assert norm(plus(link(p, drops), link(out, drops), -1)) == 0
    if phase == 0:
        assert norm(plus(out, p, -1)) == 0
    elif phase == c:
        assert norm(plus(out, link(p, drops), -1)) == 0
    else:
        assert b == c or norm(v) == 0 or norm(plus(v, p, -1)) == 0
    return out


def test():
    # Root set {0,2,3} in six positions. Move 0 and 2 to spare positions 4 and 5.
    stages = [{1: (0, -1), 4: (2, 1), 5: (3, -1)},
              {0: (4, 1), 2: (5, 1)}, {4: (0, 1), 5: (1, 1), 3: (2, 1)}]
    n = 6
    anchors = {}
    for i, (j, sign) in stages[0].items():
        anchors = plus(anchors, {(): 1, tuple(sorted((i, j))): -sign}, 64)
    tested = 0
    for length in range(n+1):
        p = plus(anchors, literal(list(range(length)), [(-1)**i for i in range(length)]))
        q = p
        for drops in stages:
            q = link(q, drops)
        c = p[()]
        # The grid has all knots. Two more points enter the clipping plateau
        # before the small and large terms, respectively, have saturated.
        levels = {F(k, 18) for k in range(19)}
        levels.update(F(i, 3)+F(1, 9)+F(1, s) for i in range(3) for s in (2000, 100000))
        for t in sorted(levels):
            y = p
            for i, drops in enumerate(stages):
                phase = c*min(1, max(0, 3*t-i))
                y = transition(y, drops, c, phase)
            if t == 1:
                assert norm(plus(y, q, -1)) == 0
            for word in product((-1, 1), repeat=n):
                assert read(y, word) >= 0
                tested += 1
        for word in product((-1, 1), repeat=3):
            a, b, d = word
            assert read(p, (a, -a, b, d, b, -d)) == read(q, word)
    return tested


if __name__ == "__main__":
    print("kernel ranks", [raw(m) for m in (3, 4, 5)])
    print("literal transition words", test())
