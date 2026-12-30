"""Exact price comparisons on supplied rectangles and on the matching control."""
from itertools import combinations, permutations, product

from switches import setup, fields, assignment


def isolate(m):
    n = 11*m//2
    singles, all_pairs, keep = setup(n, m)
    for i in range(m):
        j = m+3*i+2
        target = (('a', i, j), ('a', j, i))
        assert target in set(keep[1])-set(keep[0])
        obs = []
        for a, b in product((0, 1), repeat=2):
            x = [int(a and k == i) for k in range(m)]
            exits = {u: ((u-m)//3+1) % m for u in range(m, n)}
            exits[j] = i if b else (i+1) % m
            data = assignment(n, x, exits)
            obs.append(fields(data, singles, all_pairs))
        diffs = [(k, z+w-u-v) for k, (z, u, v, w) in enumerate(zip(*obs, strict=True))
                 if z+w != u+v]
        assert diffs == [(len(singles)+all_pairs.index(target), -2)]


def dimension(m):
    # Actual mixed labels. A full set of independent variations after dropping
    # one distinguished non-own exit per row.
    q = 9*m//2
    pair = list(combinations(range(q), 2))
    base = [(j//3+1) % m for j in range(q)]

    def point(bit=-1, change=-1, exit_to=-1, edge=None):
        ex = base.copy()
        if change >= 0:
            ex[change] = exit_to
        if edge is not None:
            ex[edge[0]] = ex[edge[1]] = -1
        v = [int(bit == i) for i in range(m)]
        v += [int(ex[j] == i) for j in range(q) for i in range(m) if i != base[j]]
        v += [int(edge == e) for e in pair]
        v += [int(bit == i and ex[3*i+a] == i) for i in range(m) for a in (0, 1)]
        v += [int(bit >= 0 and ex[3*bit+2] == bit)]
        return v

    rows = [point(i) for i in range(m)]
    rows += [point(-1, j, i) for j in range(q) for i in range(m) if i != base[j]]
    rows += [point(edge=e) for e in pair]
    rows += [point(i, 3*i+a, i) for i in range(m) for a in (0, 1)]
    rows.append(point(0, 2, 0))
    d = 3*m + q*(m-1) + len(pair) + 1
    assert point() == [0]*d and len(rows) == d
    assert all(len(row) == d and row[i] == 1 and not any(row[i+1:])
               for i, row in enumerate(rows))
    return d


def matching():
    # Complete local maximizing sets, including ties. A common addition is
    # represented by its two endpoint labels. Never break ties when summing.
    block = [tuple(int(i == j) for i, j in enumerate(p))
             for p in permutations(range(3)) if p[0] != 1]
    assert len(set(block)) == 4 and all(z == x*y for x, y, z in block)
    winners = set()
    for a, b, c in product(range(-2, 3), repeat=3):
        val = [a*x+b*y+c*z for x, y, z in block]
        assert [2*v for v in val] == [
            (2*a+c)*x+(2*b+c)*y-c*(x ^ y) for x, y, z in block]
        for x, y, z in block:
            d = 1+120*(x ^ y)
            assert 240*(a*x+b*y+c*z) == (240*a+120*c)*x+(240*b+120*c)*y+c*(1-d)
        face = tuple(i for i in range(4) if val[i] == max(val))
        winners.add(face)
        shift = [0, a-b]
        plus = {(i, j): v+w for i, v in enumerate(val) for j, w in enumerate(shift)}
        lifted = {v for v, price in plus.items() if price == max(plus.values())}
        assert lifted == {(i, j) for i in face for j in range(2) if shift[j] == max(shift)}
        assert max(plus.values()) - max(shift) == max(val)
    assert len(winners) == 15
    print("125 signed matching prices, all", len(winners), "nonempty tie sets")


if __name__ == "__main__":
    assert __debug__
    for m in (4, 8, 12):
        isolate(m)
        print("m, isolated third readings, dimension with aggregate", m, m, dimension(m))
    matching()
