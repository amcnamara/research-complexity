"""Exact grid checks for shared quadratic payments. No lift solver."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'cc-design-bundle'))
from sections import (Grid, block_pairs, corner, encoding, field_size,
                      moments, pairs, total, trade)
from toggles import grid, fields
from coupling import swap


def decode(s, raw):
    k = 3*s
    assert len(raw) == comb(k, 2)
    width = max(b.bit_length() for pq in raw.values() for b in pq)
    assert width <= comb(k, 2)**2 or width <= field_size(s)
    assert all(min(pq) >= 0 for pq in raw.values())
    y = {e: p-q for e, (p, q) in raw.items()}
    if min(y.values()) < 0:
        return 'entry'
    m = Q(sum(y.values()), comb(s, 2))
    if not m:
        return 'zero'
    h = [0]*k
    for (i, j), w in y.items():
        h[i] += w
        h[j] += w
    h = [Q(a, s-1) for a in h]
    heavy = {i for i, a in enumerate(h) if 12*a >= m}
    return m, h, y, heavy


def cost(data, selected):
    m, h, y, _ = data
    return m - sum(h[i] for i in selected) + sum(y[e] for e in combinations(sorted(selected), 2))


def common():
    laws = [{frozenset(2*i+v for i, v in enumerate(x)): Q(1, 4)
             for x in product(range(2), repeat=3) if sum(x) % 2 == p} for p in range(2)]
    fields0, fields1 = [encoding(moments(law, 9)[1]) for law in laws]
    assert fields0 == fields1
    data = decode(3, fields0)
    assert data[3] == set(range(6))
    assert min(cost(data, a) for t in range(7)
               for a in combinations(range(6), t)) == 0
    zero = dict.fromkeys(fields0, (2**83+7, 2**83+7))
    assert decode(3, zero) == 'zero'
    zero[0, 1] = (2**83+6, 2**83+7)
    assert decode(3, zero) == 'entry'

    tie, bad, free = (block_pairs(t) for t in (Q(2), Q(3, 2), Q(5, 2)))
    tests = [(tie, 0), (free, Q(1, 16))]
    for b in [0, 1, 37, 257, 2048]:
        tests.append(([v+(w-v)*Q(1, 2**b) for v, w in zip(tie, bad)], -Q(1, 8*2**b)))
    for vals, goal in tests:
        z = {e: vals[sum(i >= 5 for i in e)] for e in combinations(range(15), 2)}
        for shift in [0, 2**211+18]:
            data = decode(5, encoding(z, cancel=shift))
            assert len(data[3]) == 15
            table = {(a, b): cost(data, list(range(a))+list(range(5, 5+b)))/data[0]
                     for a in range(6) for b in range(11)}
            assert min(table.values()) == goal
            if goal <= 0:
                assert table[5, 0] == goal
    return 2*len(tests)


def distance(a, b):
    return sum((i ^ j).bit_count() for e in a for i, j in zip(a[e], b[e]))


def coupling():
    # Produce a different positive witness using only the fully free center
    # and elementary swaps of masks with at most four nonfillers.
    g = Grid(5, [(1, 1)]*2, markers=3)
    f, h = g.fill[:2]
    a, b = g.markers[:2]
    delta = trade(a, b, f, h)
    checked = 0
    for pin in product((-1, 0, 1), repeat=2):
        law = g.base.copy()
        for i, v in enumerate(pin):
            if v == -1:
                continue
            point = g.ends[i, 1-v][0]
            other = g.ends[i, v][0]
            D = frozenset([other]+g.fill[:4])
            law = total((1, law), (g.B**11, swap(D, point, a, f, h)))
        z = pairs(law)
        assert z == pairs(g.padded(pin))
        center = corner(z, 18)
        for step in (-1, 0, 1):
            raw = corner(total((1, z), (step, delta)), 18)
            data = decode(5, raw)
            assert distance(raw, center) == 4*abs(step)
            assert data[:2] == decode(5, center)[:2]
            assert set(g.fill) <= data[3]
            if step >= 0:
                paid = total((1, law), (step, swap(frozenset(g.fill[:5]), a, b, f, h)))
                assert min(paid.values()) >= 0 and pairs(paid) == data[2]
                assert all(len(A-data[3]) <= 4 for A in paid)
            target = tuple(max(v, 0) for v in pin)
            assert cost(data, g.cuts[target]) == step
            checked += 1
    return checked
def ternary(d):
    pts, colors, star, lines = grid(d)
    s = len(pts)
    W, z, positive, rho, unif = fields(s, lines)
    markers = set(range(s, 2*s))
    fill = set(range(2*s, 3*s))
    a, b, f, h = s, s+1, 2*s, 2*s+1
    change = trade(a, b, f, h)
    patterns = [(frozenset(L), 3**j) for j, L in lines]
    for i in range(s):
        patterns.append((frozenset([s+i]), s**4))
        patterns.append((frozenset([s+i, s+(i+1) % s]), s**4))

    def payment(P, S):
        # Conditional mean of g for a fixed nonfiller pattern and uniform
        # completion. It is a quadratic with a local nonfiller support.
        u, v = len(P & S), len(fill & S)
        r = s-len(P)
        return ((u-1)*(u-2)//2 + Q((u-1)*r*v, s)
                + Q(r*(r-1)*v*(v-1), 2*s*(s-1)))

    def uniform(S):
        return 1-Q(len(S), 3)+comb(len(S), 2)*unif

    assert min(uniform(range(i)) for i in range(3*s+1)) > 0
    for n in (1, 2, 3):
        pattern = frozenset(range(n))
        for u, v in product(range(n+1), range(s+1)):
            assert payment(pattern, set(range(u)) | set(range(2*s, 2*s+v))) >= 0

    if d == 4:
        centers = [pts.index(p) for p in ((0, 0, 0, 0), (1, 1, 2, 2), (2, 2, 1, 1))]
    else:
        centers = [0]
    free = [star[i][j] for j, i in enumerate(centers)]
    group = {L[0] for L in free}
    kept = [(P, w) for P, w in patterns if not P & group]
    removed = [(P, w) for P, w in patterns if P & group]
    base = {i for i, c in enumerate(colors) if c == 0} | markers
    for center in centers:
        base.update(L[2] for L in star[center])
    base = base.difference(*free)
    for i, (_, x, y) in enumerate(free):
        for j, (_, _, Y) in enumerate(free):
            assert sum(w for P, w in kept if {x, Y} <= P) == 0
            assert sum(w for P, w in removed if {x, Y} <= P) == (3**i if i == j else 0)

    calls = 0
    for fraction, values in ((0, z), (rho, positive)):
        M = 32*W*s*(s-1)*(1 if not fraction else s**16*comb(3*s, 2))
        Y = {e: int(v*M) for e, v in values.items()}
        assert all(Y[e] == v*M for e, v in values.items())
        D = 1
        while D <= M*fraction*s*s or any(Y[e] % (2*D) == D for e in change):
            D *= 2
        assert (fraction or D == 1) and D <= M*(1-fraction)*s**3/W
        raw = {}
        neighbors = {}
        for e, n in Y.items():
            rem = n % (2*D)
            q = 36*D + (2*D-rem if e in change and rem > D else 0)
            raw[e] = (n+q, q)
            if e in change:
                assert not ((n+q | q) & D)
        center = decode(s, raw)
        assert center[0] == M and fill <= center[3] and not group & center[3]
        assert max(len(P-center[3]) for P, w in patterns) <= 3
        for sign in (-1, 1):
            moves = dict(raw)
            for e, unit in change.items():
                p, q = raw[e]
                moves[e] = p+D*int(unit == sign), q+D*int(unit != sign)
            assert distance(moves, raw) == 4
            neighbors[sign] = decode(s, moves)
            assert neighbors[sign][:2] == center[:2]

        def bill(S):
            outside = S-group
            rest = sum(w*payment(P, outside) for P, w in kept)
            shared = sum(w*payment(P, S) for P, w in removed)
            answer = M*((1-fraction)*(rest+shared)/W+fraction*uniform(S))
            assert rest >= 0 and shared >= 0
            return answer

        for S in (set(), markers, group, fill, base | group,
                  set(range(0, 3*s, 2)), set(range(3*s))):
            assert bill(S) == cost(center, S)
        # The two single-marker completions have space to pay the positive trade.
        swapped = swap(frozenset(fill), a, b, f, h)
        assert pairs(swapped) == change
        assert all(len(A-center[3]) <= 2 for A in swapped)
        assert all((len(A & markers) == 1 and len(A & fill) == s-1)
                   for A, sign in swapped.items() if sign < 0)
        for bits in product(range(8), repeat=len(free)):
            S = base | {v for code, L in zip(bits, free) for j, v in enumerate(L) if code >> j & 1}
            line = sum(3**i for i, code in enumerate(bits) if code in (0, 7))
            value = M*((1-fraction)*Q(line, W)+fraction*uniform(S))
            assert bill(S) == value
            if line == 0:
                assert value-D < 0 <= value < value+D
            if len(set(bits)) == 1:
                for sign in (-1, 1):
                    assert cost(neighbors[sign], S) == value+sign*D
            calls += 1
    return calls


def free_blocks():
    results = []
    t = Q(5, 2)
    for s in (36, 60, 96):
        u = s-t
        aa = t*(t-1)/(s*(s-1))
        ab = t*u/(2*s*s)
        bb = u*(u-1)/(2*s*(2*s-1))
        z = {e: (aa, ab, bb)[sum(i >= s for i in e)]
             for e in combinations(range(3*s), 2)}
        _, _, _, heavy = decode(s, encoding(z))
        assert heavy == set(range(s, 3*s)) and comb(36, 2)*bb >= 36*u/(2*s)
        assert t+2*comb(s, 2)*aa == t*t
        value = min(1-t*i/s-u*j/(2*s)+aa*comb(i, 2)+ab*i*j+bb*comb(j, 2)
                    for i in range(s+1) for j in range(36))
        assert value > 0
        results.append(value)
    return results


if __name__ == '__main__':
    print('larger free blocks', free_blocks())
    print('signed blocks, four-bit cases', common(), coupling(), flush=True)
    for d in [2, 3, 4]:
        print('slots, original and smoothed sections', 3**d, ternary(d), flush=True)
