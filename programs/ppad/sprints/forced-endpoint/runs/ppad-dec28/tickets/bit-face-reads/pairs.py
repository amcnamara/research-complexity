"""Check the batched conditions and all touched tiles in a spaced example."""
from collections import defaultdict
from functools import cache
from itertools import product

from rim import Family
from tiles import B, R, T, L, hits, tile

RADIUS = 18
P = 9


def groups(f, t, x):
    def corr(e):
        return f.bit(x, e) ^ (e[0] == 0)

    for start in range(0, f.n, t):
        yield tuple([corr(e) == corr((i, i))
                     for i in range(start, start+t)
                     for e in f.edges if e[shore] == i and e[0] != e[1]]
                    for shore in (0, 1))


def test_conditions(f, t):
    yes = {}
    mixed = cases = 0
    length = None
    for x in range(f.N):
        batches = list(groups(f, t, x))
        passing = [(all(left), all(right)) for left, right in batches]
        Q = all(a or b for a, b in passing)
        C = all(a and b for a, b in passing)
        mixed += Q and not any(all(pair[side] for pair in passing) for side in (0, 1))
        pick = f.bit(x, (0, 0)) ^ f.bit(x, (1, 1))
        if Q:
            yes[x] = C
        for c, g, spare, e in product(range(2), repeat=4):
            conditions = [not c, not spare] + [True]*(P-3)
            conditions += [g or not (x >> i & 1) for i in range(f.M)]
            conditions += [(u and v) if e else (u or v)
                           for a, b in batches for u in a for v in b]
            if length is None:
                length = len(conditions)
            assert len(conditions) == length
            # Solve the actual P(S(v))=v equation per bit for both old
            # flag values. The solution on all flags is their product.
            fixed = [{z for z in (0, 1) if z == (0 if ok else 1-z)}
                     for ok in conditions]
            bit_back = pick if e else 0
            possible = bit_back == e and all(fixed)
            want = not c and not spare and (g or x == 0) and (C if e else Q)
            assert bool(possible) == bool(want)
            assert not possible or all(slots == {0} for slots in fixed)
            cases += 1
    assert yes[0] is False and sum(yes.values()) == 2
    print('high fields and final bits', cases, 'flags', length, 'Q', len(yes),
          'C', sum(yes.values()), 'mixed', mixed)
    return yes, length, mixed


def opposite(f, t):
    # Pins in a single shore. Opposite diagonal and shift meet consecutive indices.
    count = 0
    for side in range(2):
        for mask in range(1 << f.n):
            labels = [0 if (mask >> i) & 1 else i % 2 for i in f.rows]
            x = f.layer(labels, side)
            discarded = 0
            for start in range(0, f.n, t):
                candidates = []
                for i in range(start, start+t):
                    shift = f.shifts[i if side else (i-1) % f.n]
                    j = shift[side]
                    if (mask >> i) & 1 or (mask >> j) & 1:
                        continue
                    diag = (i, i)
                    assert (f.bit(x, diag) ^ (i == 0)) != (
                        f.bit(x, shift) ^ (shift[0] == 0))
                    candidates.append(i)
                discarded += not candidates
            assert discarded * t <= 2 * bin(mask).count('1')
            count += 1
    return count


@cache
def entries(word):
    return hits(tile(word, False))


def geometry(f, yes, flags):
    assert 2**(P-1) > 10*(RADIUS+2)
    radix = 1 << (flags+P)
    N = f.N * radix
    offset, length = 48*N, 128*N
    ports = defaultdict(lambda: [0]*4)
    ports[0, 0][B] = 1

    def link(a, b):
        h, v = ((R, B) if a < b else (L, T))
        assert abs(a-b) == 1
        ports[a, a][h] = -1
        ports[b, a][(h+2) % 4] = 1
        ports[b, a][(v+2) % 4] = -1
        ports[b, b][v] = 1

    expected = {}
    for x, common in yes.items():
        for g in (0, 1):
            if not g and x:
                continue
            a = x*radix + g*2**(P-1)
            b = a+1
            link(a, b)
            if common:
                link(b, a)
            else:
                if a:
                    expected[a] = (offset+16*a+15, 16*a+8, 1, -1)
                expected[b] = (offset+16*b+7, 16*b+1, 0, 1)

    found = {}
    for (i, j), word in ports.items():
        for x, y, o, sign in entries(tuple(word)):
            assert i == j and i not in found
            found[i] = (offset+16*i+x, 1+16*j+y, o, sign)
    assert found == expected and sum(v[-1] for v in found.values()) == 1
    assert not entries((0, 0, 0, 0))

    def label(x, y):
        if x < 0 or y < 0 or x+y > length:
            return -1
        if y == 0:
            return 1 if x <= offset+7 else 2
        i, dx = divmod(x-offset, 16)
        j, dy = divmod(y-1, 16)
        return tile(tuple(ports.get((i, j), (0, 0, 0, 0))), False)[dx, dy]

    stencils = {}
    for v, (X, Y, o, sign) in found.items():
        assert (X-offset)//16 == v and X < length//2
        key = 'base' if v == 1 else ('T' if o else 'J')
        data = []
        for dx, dy in product(range(-RADIUS, RADIUS+1), repeat=2):
            x, y = X+dx, Y+dy
            c = label(x, y)
            if v != 1:
                assert (x-offset)//(16*radix) == y//(16*radix) == v//radix
                assert c >= 0
            data.append((x % (16*radix), y % (16*radix), c))
        assert stencils.setdefault(key, data) == data
    assert set(stencils) == {'base', 'T', 'J'}
    assert any(c == -1 for _, _, c in stencils['base'])
    print('touched tiles', len(ports), 'full faces', len(found),
          'stencil templates', len(stencils), 'sites each', (2*RADIUS+1)**2)


if __name__ == '__main__':
    f = Family(4)
    yes, flags, mixed = test_conditions(f, 2)
    geometry(f, yes, flags)
    print('pin sets', sum(opposite(Family(n), t)
                           for n, t in ((4, 2), (6, 2), (8, 4))))
    assert mixed == 60
