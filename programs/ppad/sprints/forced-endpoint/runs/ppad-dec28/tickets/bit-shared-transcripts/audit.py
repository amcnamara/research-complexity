"""Finite checks for the three structural bounds. Run with assertions enabled."""

from itertools import combinations, product
from random import Random


def printed_maps(last, bits, schedule):
    """Build explicit two-name truth tables. Coordinate zero is first."""
    names = {"answer": 0}
    succ, pred = {}, {}

    def gate(left, right, op):
        def table(a, b):
            return op(a if left is not None else 0, b if right is not None else 0)
        return left if left is not None else "pad0", right if right is not None else "pad1", table

    zero = gate(None, None, lambda a, b: 0)
    copy = lambda a, b: a
    for pad in ("pad0", "pad1"):
        succ[pad] = pred[pad] = zero
    clock = lambda i: ("clock", i)
    succ[clock(1)] = gate(None, None, lambda a, b: 1)
    succ[clock(2)] = gate(clock(1), None, copy)
    for i in range(2, last):
        succ[clock(i + 1)] = gate(clock(i), clock(i - 1), int.__and__)
    for i in range(1, last):
        pred[clock(i)] = gate(clock(i + 1), None, copy)
    pred[clock(last)] = zero

    def register(name, stage, table):
        succ[name] = table
        pred[name] = gate(name, clock(stage + 1), int.__and__) if stage < last else zero
        return name

    params = iter(bits)

    def bank(name):
        value = next(params)
        return register(name, 1, gate("pad0", "pad1", lambda a, b: value if a == b == 0 else 0))

    result = schedule(bank, gate, clock, register)
    register("answer", last, gate(clock(last - 1), result, lambda a, b: a & (1 - b)))
    assert pred.keys() == succ.keys() and next(params, None) is None
    for name in succ:
        names.setdefault(name, len(names))

    def tables(network):
        for name in names:
            x, y, op = network[name]
            i, j = names[x], names[y]
            assert i != j
            yield min(i, j), max(i, j), tuple(
                op(a, b) if i < j else op(b, a) for a, b in product(range(2), repeat=2))

    return last, list(tables(succ)), list(tables(pred))


def prefix_maps(orders, bits):
    r = len(orders[0])
    d = (len(orders) - 1).bit_length()

    def schedule(bank, gate, clock, register):
        data = [bank(("x", i)) for i in range(r)]
        roots = []
        for a, order in enumerate(orders):
            parity = violation = None
            for i, j in enumerate(order, 1):
                mask = bank(("z", a, i))
                release = register(("a", a, i), i + 1, gate(data[j], clock(i), int.__and__))
                parity = register(("p", a, i), i + 2, gate(parity, release, int.__xor__))
                term = register(("v", a, i), i + 3, gate(parity, mask, int.__and__))
                violation = register(("w", a, i), i + 4, gate(violation, term, int.__or__))
            roots.append(violation)
        roots += [None] * ((1 << d) - len(roots))
        for level in range(d):
            roots = [register(("or", level, i), r + 5 + level,
                              gate(roots[i], roots[i + 1], int.__or__))
                     for i in range(0, len(roots), 2)]
        return roots[0]

    return printed_maps(r + 5 + d, bits, schedule)


def circuit_maps(bits, circuit):
    def schedule(bank, gate, clock, register):
        values = [bank(("in", i)) for i in range(len(bits))]
        for j, (x, y, op) in enumerate(circuit, 1):
            u, v = [register(("release", j, i), 2*j, gate(values[t], clock(2*j-1), int.__and__))
                    for i, t in enumerate((x, y))]
            values.append(register(("gate", j), 2*j+1, gate(u, v, op)))
        return values[-1]

    return printed_maps(2*len(circuit) + 2, bits, schedule)


def evaluate(network, word):
    return sum(table[2 * word[i] + word[j]] << k
               for k, (i, j, table) in enumerate(network))


def word(v, m):
    return [(v >> i) & 1 for i in range(m)]


def check_path(orders, bits, exhaustive=False):
    r = len(orders[0])
    expected = all(not bits[r + a*r + i] or sum(bits[j] for j in order[:i+1]) % 2 == 0
                   for a, order in enumerate(orders) for i in range(r))
    check_tables(prefix_maps(orders, bits), expected, exhaustive)


def check_tables(maps, expected, exhaustive=False):
    last, succ, pred = maps
    m = len(succ)
    path = [0]
    assert evaluate(pred, word(0, m)) == 0
    for _ in range(last):
        head = evaluate(succ, word(path[-1], m))
        assert evaluate(pred, word(head, m)) == path[-1]
        path.append(head)
    assert len(set(path)) == len(path) and (head & 1) == expected
    if exhaustive:
        assert m == 15
        edges = set()
        for v in range(1 << m):
            u = evaluate(succ, word(v, m))
            if evaluate(pred, word(u, m)) == v:
                edges.add((v, u))
        assert edges == set(zip(path, path[1:]))


def paths():
    for bits in product(range(2), repeat=2):
        check_path([[0]], bits, True)
    for bits in product(range(2), repeat=9):
        check_path([[0, 1, 2], [2, 1, 0]], bits)
    rng = Random(71)
    orders = [rng.sample(range(12), 12) for _ in range(48)]
    for _ in range(12):
        check_path(orders, [rng.randrange(2) for _ in range(12*49)])
    check_path(orders, [0] * (12*49))
    print("prefix tables passed for 131072 possible tails, 512 short and 13 full schedules")


def routing():
    # All assignments, including simultaneous arrivals on a single output.
    land, lor, xor = int.__and__, int.__or__, int.__xor__
    direct = [(0, 2, land), (1, 3, land), (0, 4, land), (1, 5, land),
              (8, 9, lor), (10, 11, lor), (12, 0, xor), (13, 1, xor),
              (14, 6, land), (15, 7, land), (16, 17, lor)]
    for bits in product(range(2), repeat=8):
        x, y, a, b, c, d, e, f = bits
        expected = ((not e or x == ((a & x) | (b & y))) and
                    (not f or y == ((c & x) | (d & y))))
        check_tables(circuit_maps(bits, direct), expected)
    # Two disjoint length-two paths. Both edge enables and the test are tied.
    links = [(0, 4, land), (1, 5, land), (10, 6, land), (11, 7, land),
             (12, 3, xor), (13, 2, xor), (14, 8, land), (15, 9, land), (16, 17, lor)]
    for x, y, u, v, a, b in product(range(2), repeat=6):
        bits = [x, y, u, v, a, b, a, b, a, b]
        check_tables(circuit_maps(bits, links), (not a or x == v) and (not b or y == u))
    print("routed schedules passed at all 256 direct assignments and 64 tied settings")


def offsets():
    for support in range(1 << 16):
        # Number the two groups and the two positions in each group from zero.
        exposed = [set() for _ in range(4)]
        for i, j in product(range(4), repeat=2):
            if support & (1 << (4*i + j)):
                exposed[2*(i % 2) + j % 2].add((i // 2, j // 2))
        keep = {0, 1}
        fewest = min(exposed, key=len)
        keep.difference_update(i for i, j in fewest)
        assert len(keep) >= 2 - support.bit_count() // 4
        assert not (set(product(keep, repeat=2)) & fewest)
    print("offsets passed on all 65536 supports")


def rank3(rows):
    pivots = {}
    for row in rows:
        w = [v % 3 for v in row]
        for i in range(len(w)):
            t = w[i]
            if t and i not in pivots:
                pivots[i] = [t * x % 3 for x in w]
                break
            if t:
                w = [(x - t*y) % 3 for x, y in zip(w, pivots[i])]
    return len(pivots)


def four_sites():
    a = [[0, 2, 2, 2], [2, 1, 2, 2], [2, 2, 1, 2], [2, 2, 2, 0]]
    b = [[2, 1, 1, 2], [1, 1, 2, 2], [1, 2, 0, 1], [2, 2, 1, 2]]
    indices = range(4)
    vectors = list(product(range(2), repeat=4))

    def form(matrix, x, y):
        return sum(matrix[i][j] * (x[i] - y[i]) * (x[j] - y[j])
                   for i, j in product(indices, repeat=2)) % 3

    assert all(m[i][j] == m[j][i] and (i == j or m[i][j])
               for m in (a, b) for i, j in product(indices, repeat=2))
    family = [[[u*a[i][j] + v*b[i][j] for j in indices] for i in indices]
              for u, v in [(1, 0), (0, 1), (1, 1), (1, -1)]]
    assert list(map(rank3, family)) == [4, 4, 4, 3]
    nbr = [{j for j, y in enumerate(vectors) if form(a, x, y) == form(b, x, y) == 0}
           for x in vectors]
    assert sum(map(len, nbr)) == 50
    assert max(len(x & y & z) for x, y, z in combinations(nbr, 3)) <= 2
    cycle = [3, 8, 5, 6, 9]
    for i, j in zip(cycle, cycle[1:] + cycle[:1]):
        assert i in nbr[j] and j in nbr[i]
    colors = [0, 0, 1, 2, 0, 1, 0, 0, 0, 1, 2, 1, 1, 1, 0, 0]
    assert all(i in row and all((colors[i] == colors[j]) == (i == j) for j in row)
               for i, row in enumerate(nbr))
    print("four sites passed for 50 reached cells, no 3 by 3, odd cycle and 3 colors")


def dot(i, j):
    return (i & j).bit_count() % 2


def transform(v):
    if len(v) == 1:
        return list(v)
    n = len(v) // 2
    a, b = transform(v[:n]), transform(v[n:])
    return [(u + sign*w) % 3 for sign in (1, -1) for u, w in zip(a, b)]


def dense():
    for mask in range(1 << 8):
        v = word(mask, 8)
        hv = transform(v)
        for i in range(8):
            assert (2*(sum(v) - hv[i])) % 3 == sum(dot(i, j)*v[j] for j in range(8)) % 3

    def partner(v):
        return (v >> 1) + 2*(v & 1)

    labels = list(product(range(4), repeat=3))
    for x, y in product(labels, repeat=2):
        rows = [i*8 + u for i, u in enumerate(x)]
        cols = [i*8 + 4 + partner(v) for i, v in enumerate(y)]
        terms = [dot(u, partner(v)) for u, v in zip(x, y)]
        responses = [
            sum(1 + int(left // 8 == right // 8 == block and (left % 8) < 4 <= right % 8)
                * dot(left % 4, right % 4) for left, right in combinations(sorted(rows + cols), 2)) % 3
            for block in range(3)]
        assert responses == terms
        assert x != y or not any(responses)
        # Use arbitrary values off this response. All disappear after filtering.
        bit = int(x == y) if not any(responses) else (x[0] ^ y[-1]) & 1
        assert (bit & int(not any(terms))) == int(x == y)
    print("dense tests passed for 256 transform inputs and 4096 one-hot pairs")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    paths()
    routing()
    offsets()
    four_sites()
    dense()
