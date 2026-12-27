"""Finite controls for the shifted inner product review. Standard library only."""
from collections import defaultdict
from itertools import combinations, product
from math import comb, prod


def parity(x, y, s):
    return sum(int(a) * int(y[(i+s) % len(x)]) for i, a in enumerate(x)) % 2


def unit(z):
    return (z > 0) - (z < 0)


# For each fixed m, a small deterministic test machine. The header and a
# predetermined initial tape are handled separately. The four results of
# step are new control, new cell, signed displacement and input advance.
def step(m, q, bit, cell):
    tag = q[0]
    if tag in ('x', 'y'):
        _, i, flags, parity_so_far, waited = q
        if bit == '#':
            return ('halt', 0), cell, 0, 0
        if bit == '1' and not waited:
            return (tag, i, flags, parity_so_far, True), cell, 0, 0
        more = i + 1 < m
        if tag == 'x':
            flags |= 1 << int(bit)
            w = (int(bit), cell[1])
            if more:
                return ('x', i+1, flags, 0, False), w, 1, 1
            if flags == 1:  # The first word is zero.
                return ('halt', 0), w, 0, 1
            return ('back', m-1, flags == 2), w, 0, 1
        if flags:  # All-ones first word, hence shift-independent parity.
            parity_so_far ^= int(bit)
        if more:
            return ('y', i+1, flags, parity_so_far, False), (cell[0], int(bit)), 1, 1
        if flags and parity_so_far == 0:
            return ('halt', 0), cell, 0, 0  # Last bit read but never advanced.
        return ('suffix', 0), (cell[0], int(bit)), 0, 1
    if tag == 'back':
        _, left, ones = q
        if left:
            return ('back', left-1, ones), cell, -1, 0
        return ('y', 0, ones, 0, False), cell, 0, 0
    if tag == 'suffix':
        if bit == '1' and q[1]+1 < m:
            return ('suffix', q[1]+1), cell, 0, 1
        if bit == '0':
            return ('end', q[1]), cell, 0, 1
        return ('halt', 0), cell, 0, 0
    if tag == 'end':
        if bit != '#':
            return ('halt', 0), cell, 0, 0
        return ('locate', q[1], 0, 0, 1-m), cell, 0, 0
    # All remaining work takes place on the marker. Relative distances
    # are bounded by m in this fixed-length control. No address is sensed.
    assert tag in ('locate', 'score') and bit == '#'
    if q[4]:
        motion = unit(q[4])
        return q[:4] + (q[4]-motion,) + q[5:], cell, motion, 0
    _, s, i, acc = q[:4]
    j = (i+s) % m
    if tag == 'locate':
        return ('score', s, i, acc, j-i, cell[0]), cell, 0, 0
    acc ^= q[5] & cell[1]
    if i+1 == m:
        return ('halt', acc), cell, 0, 0
    return ('locate', s, i+1, acc, i+1-j), cell, 0, 0


def run(m, word):
    if not word.startswith('1'*m+'0'):
        return 0, []
    payload = word[m+1:] + '#'
    # Any fixed marking below can be prepared while holding the header.
    tape = [(i % 2, (i+1) % 2) for i in range(m)]
    q, head, cursor = ('x', 0, 0, 0, False), 0, 0
    log = []
    while q[0] != 'halt':
        q, tape[head], move, take = step(m, q, payload[cursor], tape[head])
        assert abs(move) <= 1 and take in (0, 1)
        cursor += take
        log.append((head, move, take, cursor, payload[cursor], q))
        head += move
        assert 0 <= head < m and len(log) < 20*m*m + 30
    return q[1], log


def record(log, m, b, u):
    owners, switches = [], []
    old = 0
    for h, move, take, n, front, q in log:
        tile = (h+u)//b
        if take and n <= 2*m-1:
            owners.append(tile)
        if (h+move+u)//b != tile:
            switches.append((move, q, front, n-old))
            old = n
    assert len(owners) == 2*m-1
    return tuple(owners), tuple(switches)


def tapes():
    trials = holds = early = products = variable = malformed = 0
    for m in (2, 3, 4, 5):
        words = [''.join(bits) for bits in product('01', repeat=m)]
        header = '1'*m+'0'
        paths = {}
        for x, y in product(words, repeat=2):
            prefix = header+x+y
            for z in (prefix[:-1], prefix, prefix+'1'*m+'0', prefix+'00', prefix+'01',
                      '0'+prefix, prefix+'1'):
                assert not run(m, z)[0]
                malformed += 1
            locations = None
            for s in range(m):
                ans, log = run(m, prefix+'1'*s+'0')
                assert ans == parity(x, y, s)
                trials += 1
                if '1' not in x:
                    continue
                marked = [h for h, _, take, n, _, _ in log if take and n <= 2*m-1]
                assert len(marked) == 2*m-1 and (locations is None or marked == locations)
                locations = marked
                early += int(log[-1][3] == 2*m-1)
                holds += sum(move != 0 and not take for _, move, take, _, _, _ in log)
                paths[x, y, s] = (ans, log)
        for b in range(1, m+1):
            groups = defaultdict(list)
            for (x, y, s), (ans, log) in paths.items():
                total = 0
                for u in range(b):
                    owners, switches = record(log, m, b, u)
                    total += len(switches)
                    groups[s, u, ans, y[-1], switches].append((owners, x+y[:-1], len(log)))
                assert total == sum(abs(item[1]) for item in log)
            for group in groups.values():
                owners = group[0][0]
                assert all(row[0] == owners for row in group)
                projections = [{tuple(bits[i] for i, z in enumerate(owners) if z == tile)
                                for _, bits, _ in group} for tile in set(owners)]
                assert prod(map(len, projections)) == len(group)
                products += int(sum(len(p) > 1 for p in projections) >= 2)
                variable += int(len({row[2] for row in group}) > 1)
    assert products and early and holds and variable
    print('valid runs', trials, 'malformed', malformed, 'moves on holds', holds,
          'unadvanced last bits', early, 'multi-tile products', products,
          'variable-duration groups', variable)


def partitions(m, prefix=(0,)):
    if len(prefix) == m:
        yield prefix
    else:
        for v in range(max(prefix)+2):
            yield from partitions(m, prefix+(v,))


def assignments(m):
    if m <= 9:
        yield from partitions(m)
    else:
        for step in (1, 2, 3, 4):
            yield tuple(i//step for i in range(m))
            yield tuple(i % (m//step) for i in range(m))
        yield tuple(0 if i < 2 else i for i in range(m))


def matchings():
    observed = light = mixed = 0
    for m in (6, 8, 9, 12):
        for owner in set(assignments(m)):
            sizes = [owner.count(z) for z in set(owner)]
            for k in range(1, m+1):
                big = [v for v in sizes if 4*v >= k]
                assert k*len(big) <= 4*m
                observed += comb(m, k)
                if 4*sum(big) >= m:
                    continue
                for shifts in combinations(range(m), k):
                    # Optimize the tile of each y position independently
                    # to maximize the number of internal edges.
                    separated = [0]*k
                    for j in range(m-1):
                        tiles = [owner[(j-s) % m] for s in shifts]
                        best = max(set(tiles), key=tiles.count)
                        for u, z in enumerate(tiles):
                            separated[u] += int(z != best)
                    assert 8*sum(separated) >= 3*m*k
                    assert 4*sum(8*v >= m for v in separated) >= k
                    light += 1
                    mixed += int(bool(big))
    assert light and mixed
    print('partition and subset choices', observed, 'light cases', light,
          'with nonempty heavy part', mixed)


def signs():
    checks = tight = 0
    for r in range(5):
        n = 1 << r
        masks = [sum(((x & y).bit_count() % 2) << y for y in range(n)) for x in range(n)]
        for columns in range(1 << n):
            # Rows proportional up to a sign on these columns form a class.
            # Subtract any one row index by XOR to move its class to zero.
            rows = sum((mask & columns) in (0, columns) for mask in masks)
            size = rows*columns.bit_count()
            assert size <= n
            checks += 1
            tight += int(size == n)
    print('signed projection choices', checks, 'tight', tight)


def missing_front():
    # x=(1,a), y=(b,1), s=0. At the switch on a hold of y[0], retain
    # a XOR b in the state. On the other side recover a using y[0].
    def boundary(a, b):
        return (1, a ^ b, b, 2)  # direction, control, front, gap
    left, right = boundary(0, 0), boundary(1, 1)
    assert left != right and left[:2]+left[3:] == right[:2]+right[3:]
    table = [parity('1'+a, b+'1', 0) for a, b in product('01', repeat=2)]
    assert table == [0, 1, 1, 0]
    print('deleting the exposed bit would combine the two zeros', table)


if __name__ == '__main__':
    tapes()
    matchings()
    signs()
    missing_front()
