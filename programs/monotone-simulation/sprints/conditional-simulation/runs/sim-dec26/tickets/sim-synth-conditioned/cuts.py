"""Finite semantic checks of the proof filter in cuts.md. Python 3.10+."""
from itertools import combinations, product


def subsets(s):
    t = s
    while True:
        yield t
        if not t:
            return
        t = (t - 1) & s


def charge():
    rows = 0
    for a, b, l, k, t in product(range(8), repeat=5):
        cost = sum(x.bit_count() for x in (a & ~l, b & ~k, (l | k) & ~t))
        assert ((a | b) & ~t).bit_count() <= cost
        rows += 1
    for a, b, r in product(range(16), repeat=3):
        l, k, t = a & (b | r), b & (a | r), (a | b) & r
        assert ((a | b) & ~t).bit_count() == sum(
            x.bit_count() for x in (a & ~l, b & ~k, (l | k) & ~t))
        rows += 1
    return rows


def legal(ok, out, inp):
    # A false output needs a strictly earlier false borrowed gate.
    missed = inp & ~ok
    bad = out & ~ok
    return not bad or (missed != 0 and (missed & -missed) < (bad & -bad))


def joins():
    checked = crossed = 0
    # Strongest demanded outputs and weakest external assumptions.
    for ok in range(16):
        valid = [(o, i) for o, i in product(range(16), repeat=2)
                 if not (o & i) and legal(ok, o, i)]
        for (a, l), (b, k) in product(valid, repeat=2):
            assert legal(ok, a | b, (l | k) & ~(a | b))
            checked += 1
            crossed += bool(a & k and b & l)
    assert crossed > 0
    return checked, crossed


# Four flags, three gates. Nonnegative indices are flags, -i-1 is gate i.
def evaluate(gates, flags, borrowed):
    out = 0
    for i, (x, y, op) in enumerate(gates):
        def value(wire):
            return (flags >> wire if wire >= 0 else out >> ~wire) & 1
        high = value(x) & value(y) if op else value(x) | value(y)
        if (borrowed >> i) & 1 or high:
            out |= 1 << i
    return out


def filter_rows(gates, w, d, limit):
    # Each value packs the 16 input truth bits. Store minimum required
    # charges separately by keeping exactly attainable charges only.
    states = {}
    sets = [x for x in range(16) if x.bit_count() <= d]
    names = [x for x in range(8) if x.bit_count() <= w]
    for p, i in product(sets, names):
        table = sum(1 << x for x in range(16) if p & x == p)
        made = evaluate(gates, p, i) & ~i
        for o, l in product(subsets(made), sets):
            c = (p & ~l).bit_count()
            if o and o.bit_count() <= w and c <= limit:
                key = o, i, l, c
                states[key] = states.get(key, 0) | table
    # For this finite test disallow dropping borrowed assumptions other
    # than supplied names. Real cut states have exactly these assumptions.
    for _ in range(2):
        nxt = states.copy()
        for ((a, i, l, c), va), ((b, j, k, e), vb) in combinations(states.items(), 2):
            if c + e > limit:
                continue
            u = (i | j) & ~(a | b)
            if u.bit_count() > w:
                continue
            for t in sets:
                price = c + e + ((l | k) & ~t).bit_count()
                if price > limit:
                    continue
                for out in subsets(a | b):
                    if not out or out.bit_count() > w:
                        continue
                    key = out, u, t, price
                    nxt[key] = nxt.get(key, 0) | (va & vb)
        states = nxt
    accepted = 0
    for c in range(limit + 1):
        accepted |= states.get((4, 0, 0, c), 0)
    possible = sum(1 << x for x in range(16)
                   if any(evaluate(gates, p, 0) & 4 for p in subsets(x)
                          if p.bit_count() <= limit))
    assert not accepted & ~possible
    return accepted, possible


def dag_tests():
    rows = 0
    # Each proof is a binary tree with up to one shared label at any cut
    # or a DAG sharing gate 0 by fan-out (second wiring).
    for wires in (((0, 1), (1, 2), (-1, -2)),
                  ((0, 1), (-1, 3), (-1, -2)),
                  ((0, 1), (2, 3), (-1, -2))):
        for ops in product([0, 1], repeat=3):
            gates = [(*args, op) for args, op in zip(wires, ops)]
            for limit in range(1, 5):
                a, b = filter_rows(gates, 2, 1 if limit == 1 else 2, limit)
                assert a == b
                rows += 16
    return rows


if __name__ == "__main__":
    print("charge rows", charge())
    print("joins, bidirectional joins", joins())
    print("DAG truth rows", dag_tests())
