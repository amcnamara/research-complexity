"""Finite gate checks for the two local alphabets and the role of references."""
from itertools import combinations, product
from math import ceil, comb, log
from random import Random


class Gates:
    """Each integer is a truth column. Count sites, including redundant ones."""

    def __init__(self, count):
        self.ones = (1 << count) - 1
        self.size = 0

    def meet(self, items):
        seq = iter(items)
        value = next(seq, self.ones)
        for item in seq:
            value &= item
            self.size += 1
        return value

    def join(self, items):
        seq = iter(items)
        value = next(seq, 0)
        for item in seq:
            value |= item
            self.size += 1
        return value


def blocks(n, edges, green):
    """Each green component and each red singleton is one block."""
    parts = [{u} for u in range(n)]
    for u, v in edges:
        if {u, v} <= green:
            a = next(p for p in parts if u in p)
            b = next(p for p in parts if v in p)
            if a != b:
                parts.remove(b)
                a.update(b)
    return parts


def partitions(n, edges, h):
    """Keep a color choice only when it newly isolates a requested support."""
    target = {frozenset(s) for i in range(h + 1)
              for s in combinations(range(n), i)}
    for bits in range(1 << n):
        green = {u for u in range(n) if bits >> u & 1}
        parts = blocks(n, edges, green)
        hit = {s for s in target if s <= green
               and all(not p & s or p <= s for p in parts)}
        if hit:
            target -= hit
            yield [(sorted(p), p <= green) for p in parts]
    assert not target


def tree_test(gates, group, edges, inc, alpha, local, loose):
    """OR over chord symbols, then positive messages from leaves to root."""
    order = [group[0]]
    tree = {}
    for u in order:
        for e in inc[u]:
            i, j = edges[e]
            v = i + j - u
            if v in group and v not in order:
                tree[e] = v
                order.append(v)
    assert sorted(order) == group
    chords = [e for e, (u, v) in enumerate(edges)
              if u in group and v in group and e not in tree]
    roots = []
    for choice in product(alpha, repeat=len(chords)):
        pins = dict(zip(chords, choice))
        msg = {}
        for u in reversed(order):
            replies = {a: [] for a in alpha}
            for z, bit in local[u].items():
                contributions = [bit]
                key = alpha[0]
                for e, a in zip(inc[u], z):
                    if e in tree:
                        if tree[e] == u:
                            key = a
                        else:
                            contributions.append(msg[tree[e]][a])
                    elif (e in pins or not loose) and a != pins.get(e, alpha[0]):
                        break
                else:
                    replies[key].append(gates.meet(contributions))
            msg[u] = {a: gates.join(bits) for a, bits in replies.items()}
        roots.append(msg[order[0]][alpha[0]])
    return gates.join(roots)


def assemble(gates, W, weights, edges, inc, alpha, local, loose=False):
    n = len(inc)
    h = min(n, W // min(weights))
    outputs = []
    for groups in partitions(n, edges, h):
        table = [gates.ones] * (W + 1)
        for group, green in groups:
            price = sum(weights[u] for u in group)
            idle = gates.meet(local[u][(alpha[0],) * len(inc[u])] for u in group)
            active = 0
            if green and price <= W:
                active = tree_test(gates, group, edges, inc, alpha, local, loose)
            table = [gates.join((gates.meet((idle, table[t])),
                                 gates.meet((active, table[t-price] if t >= price else 0))))
                     for t in range(W + 1)]
        outputs.append(table[W])
    assert 1 <= len(outputs) <= ceil(2 ** (4*h) * (1 + h*log(n+1)))
    return gates.join(outputs), len(outputs)


def marginal_table(gates, q, ports, tuples):
    # XOR is used on fixed wire indices. No XOR of input-dependent gates.
    d = len(tuples[0])
    states = list(product(range(1 << q), repeat=d))
    reached = {z: 0 for z in states}
    reached[(0,) * d] = gates.ones
    for port, row in zip(ports, tuples):
        reached = {
            z: gates.join((reached[z], gates.meet((
                port, reached[tuple(y ^ (1 << a) for y, a in zip(z, row))]))))
            for z in states}
    # Independent reference by explicit odd subsets of tuples.
    direct = {}
    for size in range(1, len(tuples) + 1, 2):
        for chosen in combinations(range(len(tuples)), size):
            val = gates.ones
            parities = [0] * d
            for i in chosen:
                val &= ports[i]
                for j, a in enumerate(tuples[i]):
                    parities[j] ^= 1 << a
            key = tuple(parities)
            direct[key] = direct.get(key, 0) | val
    keep = {z: val for z, val in reached.items() if all(a.bit_count() % 2 for a in z)}
    assert keep == direct
    return keep


def exercise(n, q, edges, budgets):
    inc = [[e for e, pair in enumerate(edges) if u in pair] for u in range(n)]
    weights = [q**len(es) - 1 for es in inc]
    m = sum(weights) + n
    if m <= 16:
        count = 1 << m
        ports = [(((1 << count)-1) // ((1 << (2 << i))-1))
                 * (((1 << (1 << i))-1) << (1 << i)) for i in range(m)]
    else:
        count = 4096
        rng = Random(32 + m)
        ports = [rng.getrandbits(count) for _ in range(m)]
    full = (1 << count)-1
    for odd in (False, True):
        alpha = [i for i in range(1 << q) if i.bit_count() % 2] if odd else list(range(q))
        prep = Gates(count)
        start = 0
        local = []
        for es in inc:
            rows = list(product(range(q), repeat=len(es)))
            curr = ports[start:start+len(rows)]
            start += len(rows)
            local.append(marginal_table(prep, q, curr, rows)
                         if odd else dict(zip(rows, curr)))
        assert prep.size <= (2*m*2**(3*q) if odd else 0)
        # Reference truth columns enumerate all edge symbols globally.
        exact = [0] * (sum(weights)+1)
        for z in product(alpha, repeat=len(edges)):
            answer = full
            cost = 0
            for u, es in enumerate(inc):
                labels = tuple(z[e] for e in es)
                answer &= local[u][labels]
                if any(a != alpha[0] for a in labels):
                    cost += weights[u]
            exact[cost] |= answer
        wrong = size = 0
        for W in budgets:
            gates = Gates(count)
            actual, J = assemble(gates, W, weights, edges, inc, alpha, local)
            expected = 0
            for bits in exact[:W+1]:
                expected |= bits
            assert actual == expected
            loose, _ = assemble(Gates(count), W, weights, edges, inc, alpha, local, True)
            assert loose & expected == expected
            wrong += (loose ^ expected).bit_count()
            # Square the nonintegral part to check the estimate with integers.
            extra = gates.size - J * (1+n*(1+3*(W+1)))
            if extra > 0:
                assert extra**(2*(q**3-1)) <= (
                    (J*n*5*len(alpha)**4)**(2*(q**3-1)) * len(alpha)**W)
            size = max(size, gates.size + prep.size)
        assert wrong
        print(n, q, "odd" if odd else "row", "tests", count*len(budgets),
              "max gates", size, "wrong without boundary", wrong)


def references(r, h):
    """A binary preferred switch or an impossible marginal at each chosen end."""
    cap = sum(comb(r, i) for i in range(h+1))
    maximum = 0
    for ref in product((0, 1, 2), repeat=r):
        permitted = sum(sum(a != b for a, b in zip(z, ref)) <= h
                        for z in product((0, 1), repeat=r))
        maximum = max(maximum, permitted)
    assert maximum == cap
    print("switches", r, h, "references", 3**r, "largest coverage", cap, "of", 2**r)


if __name__ == "__main__":
    triangle = [(0, 1), (1, 2), (2, 0)]
    square = [(0, 1), (1, 2), (2, 3), (3, 0)]
    exercise(3, 2, triangle, range(10))
    exercise(4, 2, square, range(13))
    exercise(4, 2, square + [(0, 2)], range(21))
    exercise(3, 3, triangle, (0, 8, 16, 24))
    for radius in range(3):
        references(7, radius)
