"""Compare direct and edited costs exhaustively for tiny circuits.
One address bit z, one bit x in the terminal block, one switch y.
Keep every nonconstant baseline, even those not having the marker.
"""
from itertools import product

FF = 15
ordinary = (0, FF, 12, 10)


def calc(op, a, b):
    return (a & b, a | b, FF ^ a)[op]


def gates(n):
    for i in range(n):
        yield 2, (i,)
        for j in range(i+1):
            for op in (0, 1):
                yield op, (j, i)


def forward(circuit):
    # ro[i] is an old node's pair of source indices. Direct readers of
    # y can have a prior y reader as the other child. No gate is re-ordered.
    ro = [(i, i) for i in range(4)] + [(0, 1)]
    base = []
    charged = set()
    removed = 0
    for op, pins in circuit:
        if 4 in pins:
            removed += 1
            other = ro[pins[0] if pins[-1] == 4 else pins[-1]]
            pair = ((0, other[1]), (other[0], 1), (1, 0))[op]
        else:
            pair = (len(base)+4,)*2
            pin_pairs = tuple(ro[i] for i in pins)
            charged.update(i for i in pins if ro[i][0] != ro[i][1])
            base.append((op, pin_pairs))
        ro.append(pair)
    if ro[-1][0] != ro[-1][1]:
        charged.add(len(ro)-1)
    assert len(charged) <= removed
    for i in charged:
        a, b = ro[i]
        assert a == 0 or b == 1 or (a, b) == (1, 0)
    return base, ro[-1]


def evaluate(base, out, side):
    values = list(ordinary)
    for op, pins in base:
        values.append(calc(op, values[pins[0][side]], values[pins[-1][side]]))
    return values[out[side]]


def run(circuit, y):
    values = list(ordinary)+[y]
    for op, args in circuit:
        values.append(calc(op, values[args[0]], values[args[-1]]))
    return values[-1]


def direct(bound):
    starts = {(12, 12): 0, (10, 10): 0}
    count = cascades = 0
    for t in range(1, bound+1):
        for trace in product(*(gates(i+5) for i in range(t))):
            count += 1
            a, b = run(trace, 0), run(trace, FF)
            edited, out = forward(trace)
            assert evaluate(edited, out, 0) == a
            assert evaluate(edited, out, 1) == b
            cascades += any(4 in pins and any(i >= 5 and 4 in trace[i-5][1] for i in pins)
                            for _, pins in trace)
            if a not in (0, FF):
                starts.setdefault((a, b), t)
    print(count, "direct graphs,", cascades, "with nested readers")
    return starts


def paired_pins(n):
    # Independent enumeration of allowable grouped rewiring. All changes
    # with the same pair of source indices may use the same gate.
    for a, b in product(range(n), repeat=2):
        if a == b or a == 0 or b == 1 or (a, b) == (1, 0):
            yield a, b


def inverse(bound):
    price = {}
    count = 0

    def visit(values, used, t):
        nonlocal count
        n = len(values)
        pairs = list(paired_pins(n))
        for p in pairs:
            a, b = p
            cost = t+len(used)+int(a != b and p not in used)
            x, z = values[a][0], values[b][1]
            if cost <= bound and x not in (0, FF):
                count += 1
                price[x, z] = min(cost, price.get((x, z), cost))
        if t+len(used) >= bound:
            return
        for i, a in enumerate(pairs):
            newly = used | ({a} if a[0] != a[1] else set())
            if t+1+len(newly) > bound:
                continue
            for b in pairs[:i+1]:
                charged = newly | ({b} if b[0] != b[1] else set())
                if t+1+len(charged) > bound:
                    continue
                for op in range(3 if a == b else 2):
                    val = tuple(calc(op, values[a[q]][q], values[b[q]][q]) for q in (0, 1))
                    visit(values+[val], charged, t+1)

    visit([(v, v) for v in ordinary], set(), 0)
    print(count, "charged outputs,", len(price), "distinct pairs,",
          sum(not z & 3 for _, z in price), "with terminal support")
    return price


def adverse():
    checked = 0
    for a in range(2, 10):
        for b in range(1, a):
            for bits in product((0, 1), repeat=a):
                for y, beta, leading, final in product((0, 1), repeat=4):
                    if final and not leading:
                        continue
                    fixed = [x | y for x in bits[:b]]
                    nextbit = bits[b] & ((1-y) | ((1-beta) & int(all(bits[:b]))))
                    moved = tuple(fixed+[nextbit])+bits[b+1:]
                    assert y or moved == bits
                    for value in (0, 1):
                        def lookup(address):
                            if not leading:
                                return value
                            if not final:
                                return 0
                            if all(address[:b]):
                                return int(not all(address))
                            return value

                        got = lookup(moved) & ((1-y) | leading)
                        want = final & int(beta or not all(bits)) if y else lookup(bits)
                        assert got == want
                        checked += 1
    print(checked, "subcube evaluations")


def linear():
    cases = all_targets = 0
    # Exact first and second moments with all linear maps and target vectors.
    for d in (1, 2, 3):
        for r in (1, 2, 3):
            m = 2**r
            for mask in range(1 << (2**d)):
                rows = [i for i in range(2**d) if mask >> i & 1]
                total = square = cover = 0
                for mat in product(range(2**d), repeat=r):
                    cells = [0]*m
                    for word in rows:
                        key = sum(((v & word).bit_count() & 1) << i for i, v in enumerate(mat))
                        cells[key] += 1
                    total += sum(cells)
                    square += sum(x*x for x in cells)
                    cover += all(cells)
                n = (2**d)**r
                assert total == n*len(rows)
                assert square*m == n*len(rows)*(m-1+len(rows))
                assert (n-cover)*len(rows) <= n*m*m
                cases += 1
                all_targets += cover
    print(cases, "moment tests,", all_targets, "full linear images")


if __name__ == "__main__":
    assert direct(3) == inverse(3)
    adverse()
    linear()
