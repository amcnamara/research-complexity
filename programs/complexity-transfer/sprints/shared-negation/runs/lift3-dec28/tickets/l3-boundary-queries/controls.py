"""Matched and blank controls, repeated intervals, and pure-wire witnesses."""

from itertools import product


def star(symbol, queries, blank=0):
    # The first table of the scalar control. Hold all off-edge bits fixed.
    # A literal is (source row, bit or full symbol).
    clauses = [[(i+1, 0), (i+1, 1)] for i in range(4)]
    for mask in product((1, 2, 3), repeat=4):
        center = [(0, j) for j in range(16)
                  if all(t >> (j >> i & 1) & 1 for i, t in enumerate(mask))]
        leaves = [(i+1, j) for i, t in enumerate(mask) for j in (0, 1) if not (t >> j & 1)]
        clauses.append(center+leaves)

    def lit(pair, center, query, erased):
        i, val = pair
        if not i:
            return center == val
        return not (erased >> (i-1) & 1) and (query >> (i-1) & 1) == val

    mixed = []
    gates = 0
    answer = None
    for clause in clauses:
        order = []
        for index in (0, 1):
            witness = next(z for z in clause if lit(z, index, index, 0))
            if witness not in order:
                order.append(witness)
        order.extend(z for z in clause if z not in order)
        value = lit(order[0], symbol, queries, blank)
        pure = True
        for z in order[1:]:
            gates += 1
            value |= lit(z, symbol, queries, blank)
            if pure and z[0] != order[0][0]:
                pure = False
            if not pure:
                mixed.append(value)
        if answer is None:
            answer = value
        else:
            answer &= value
            mixed.append(answer)
            gates += 1
    assert gates == 479
    return answer, mixed


def opposite(symbol, query, blank=0):
    # Designated edge at bit zero. Center fixed, other query positions free.
    a, b = symbol & 1, query & 1
    conflict = [(a, b) == (i, 1-i) and not (blank & 1) for i in (0, 1)]
    gate = any(conflict)
    gated = [gate and symbol == i for i in range(16)]
    gated += [gate and b == i % 2 for i in range(16)]
    projected = [symbol >> 1 == i for i in range(8)] + [not (blank & 1)]*8
    return gate, (conflict, gated, projected)


def falls(signs):
    v = sorted(set(2*t+b for t, b in signs))
    return sum(a % 2 and not b % 2 for a, b in zip(v, v[1:]))


def price():
    assert star(0, 0) == star(1, 1)
    assert star(0, 0, 1) != star(1, 1, 1)
    for blank in (0, 1):
        assert opposite(0, 0, blank) == opposite(1, 1, blank)
    # 0011 and 0101 both change edge one. Their mutual comparison does not.
    tasks = [(0, 1), (0, 3), (0, 5), (3, 5)]
    tests = []
    for x, y in tasks:
        for a, b in ((x, y), (y, x)):
            changes = a ^ b
            for u, v, mask in ((a, a, 0), (a, a, changes), (a, a, 15), (a, b, 0)):
                yes, _ = star(u, v, mask)
                flag, _ = opposite(u, v, mask)
                assert yes == (u == v and mask == 0)
                assert flag == ((u ^ v) & 1)
                tests.append((flag, yes))
    for m in range(1, 257):
        a = [(0, True)]
        b = [(m, True)]
        charged = []
        for j in range(m):
            for flag, yes in tests:
                a.append((0, yes))
                b.append((j+flag, yes))
                if flag and not yes:
                    charged.append((j, j+1))
        assert len(charged) == 6*m and len(set(charged)) == m
        assert falls(a) == 0 and falls(b) == m
    print('local executions, selector lengths, largest duplicate and distinct counts',
          len(tests), m, len(charged), len(set(charged)))


def intervals():
    n = 0
    for mask in range(1, 1 << 14):
        signs = [(i//2, i % 2) for i in range(14) if mask >> i & 1]
        gaps = {(a, b) for a, u in signs for b, v in signs if u and not v and a < b}
        best = [0]*7
        for b in range(1, 7):
            best[b] = max([best[b-1]] + [best[a]+1 for a, j in gaps if j == b])
        assert falls(signs) == best[-1]
        n += 1
    print('sign sets with the exact interval optimum', n)


def rectangles():
    n = 0
    for e in range(1, 5):
        size = 2**e
        avoid = [sum(1 << a for a in range(size) if (a & v).bit_count() % 2 != b)
                 for v in range(1, size) for b in (0, 1)]
        for points in range(1, 1 << size):
            excluded = sum(points & ~m == 0 for m in avoid)
            assert points.bit_count()*excluded <= size-1
            n += 1
    print('nonempty point sets against every avoiding hyperplane', n)


if __name__ == '__main__':
    price()
    intervals()
    rectangles()
