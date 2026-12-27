"""Reproduce the reread schedule, the semantic counterexample and the bounds."""

from itertools import product
from math import comb
from random import Random

from scan import FAIL, FILL, MISS, SELECT, Scan, machine


def run(p, x, i, table):
    # The ordinary, one-wire-at-a-time interpreter.
    state = p.initial
    addressed = table_reads = mask = 0
    for t in range(p.length):
        kind, wire, low, high = p.gate(t, state)
        if kind == "V":
            assert wire == table_reads
            v = table >> wire
            table_reads += 1
        else:
            assert 0 <= wire < p.n
            v = (i if kind == "i" else x) >> (p.n-1-wire)
            addressed += 1
            mask |= 1 << (wire + p.n*(kind == "i"))
        state = high if v & 1 else low
    assert mask == (1 << (2*p.n))-1
    assert (addressed, table_reads) == (p.D, 1 << p.n)
    assert p.answer(state) == (int(x == i) & (table >> i))


def reach(p):
    # All reply histories, including inconsistent repetitions. A state in
    # this construction must determine the table prefix and coverage mask.
    live = {p.initial: (0, 0)}
    peak = 1
    edges = 0
    temporary = set()
    for t in range(p.length):
        new = {}
        for s, (j, mask) in live.items():
            kind, wire, low, high = p.gate(t, s)
            if s in (MISS, FILL):
                temporary.add((p.owner(t), s))
            if kind == "V":
                assert wire == j < 1 << p.n
                if s == SELECT:
                    assert t-j == p.D
                j += 1
            else:
                assert kind in ("x", "i") and 0 <= wire < p.n
                mask |= 1 << (wire + p.n*(kind == "i"))
            for child in (low, high):
                assert new.setdefault(child, (j, mask)) == (j, mask)
                edges += 1
        live = new
        peak = max(peak, len(live))
        assert peak <= p.width
    for state, (j, mask) in live.items():
        assert j == 1 << p.n and p.length-j == p.D
        assert mask == (1 << (2*p.n))-1
        assert p.answer(state) in (0, 1)
    if p.n >= 3:
        assert temporary == set(product(range(p.g), (MISS, FILL)))
    return peak, edges


def diagonal(p, i):
    # The reach test above covers the skipped interior gates at small n.
    # For long blocks use the two endpoints and the full duration. This
    # acceleration is in the tester only. scan.py has no jump gate.
    s, t, cells = p.initial, 0, 0
    while s != SELECT:
        kind, wire, lo, hi = p.gate(t, s)
        if kind == "V":
            assert s >= 0 and wire == cells
            B = p.levels[s].block
            assert hi == lo
            if B > 1:
                assert lo == s
                k, end, lo, hi = p.gate(t+B-1, s)
                assert k == "V" and end == cells+B-1 and lo == hi
            cells += B
            t += B
            s = lo
        else:
            assert kind in ("i", "x") and 0 <= wire < p.n
            s = hi if (i >> (p.n-1-wire)) & 1 else lo
            t += 1
        assert t <= p.D+i and s != FAIL
    kind, j, lo, hi = p.gate(t, s)
    assert kind == "V" and t == p.D+i and cells == i == j
    assert (p.answer(lo), p.answer(hi)) == (0, 1)


def false_path():
    # The four-layer prefix from lower.md at a fixed table. The two
    # occurrences called "head" are tests of the very same address bit.
    def prefix(a, b):
        return ("head", "repeat" if a == 0 else "V0", "head", "V0" if b == 0 else "repeat")

    actual = [prefix(a, a) for a in range(2)]
    mixed = [prefix(a, b) for a, b in product(range(2), repeat=2)]
    assert all(word[:2] in [p[:2] for p in actual] and
               word[2:] in [p[2:] for p in actual] for word in mixed)
    # The twelve remaining wires plus a single extra repeat.
    total = lambda word: 6 + sum(q != "V0" for q in word)
    assert list(map(total, actual)) == [9, 9]
    assert sorted(map(total, mixed)) == [8, 9, 9, 10]


def count_paths():
    # Four layers, two states, two address bits. Each gate either reads a
    # fixed data bit (unary after restriction) or tests a bit of the common
    # address. Different replies can merge. Repetitions must be consistent.
    options = [(-1, 0, 0), (-1, 1, 1)]
    options += list(product(range(2), repeat=3))
    divergent = tested = 0
    for gates in product(options, (-1, 0, 1), (-1, 0, 1), options, (-1, 0, 1), (-1, 0, 1)):
        # Two diamonds. Each has an arbitrary gate followed by two
        # unary or test vertices which rejoin at the next layer.
        layers = [(gates[0],), tuple((j, 0, 0) for j in gates[1:3]),
                  (gates[3],), tuple((j, 0, 0) for j in gates[4:6])]
        edges = [set() for _ in layers]
        bound = 0
        for addr in range(4):
            s = cost = 0
            for t, layer in enumerate(layers):
                j, lo, hi = layer[s]
                child = hi if j >= 0 and (addr >> j) & 1 else lo
                edges[t].add((s, child, int(j >= 0)))
                cost += j >= 0
                s = child
            bound = max(bound, cost)
        distance = longest = {0: 0}
        marks = 0
        for layer in edges:
            marks += len({s for s, _, mark in layer if mark})
            minimum, maximum = {}, {}
            for s, child, mark in layer:
                assert distance[s] + mark <= bound
                minimum[child] = min(minimum.get(child, 5), distance[s]+mark)
                maximum[child] = max(maximum.get(child, 0), longest[s]+mark)
            distance, longest = minimum, maximum
        assert marks <= bound * (1+bound)
        divergent += max(longest.values()) > bound
        tested += 1
    assert divergent > 0
    print(f"graph descriptions={tested}, longest path exceeds actual budget={divergent}")


def main():
    false_path()
    count_paths()
    runs = 0
    for n in (2, 3):
        p = machine(n)
        for x, i, v in product(range(1 << n), range(1 << n), range(1 << (1 << n))):
            run(p, x, i, v)
            runs += 1
    print(f"all small inputs={runs}")
    rng = Random(71203)
    edges = runs = 0
    for n in range(2, 17):
        p = machine(n)
        peak, count = reach(p)
        edges += count
        print(f"n={n} peak={peak} cap={p.width} edges={count}")
        if 3 <= n <= 13:
            for i in range(1 << n):
                diagonal(p, i)
                runs += 1
        if n >= 4:
            for _ in range(4):
                i = rng.getrandbits(n)
                table = rng.getrandbits(1 << n)
                run(p, i, i, table)
                run(p, i ^ (1 << rng.randrange(n)), i, table)
    for n in (14, 15, 16, 17, 23, 29, 32, 33, 63, 64, 65, 127, 128, 129, 255, 256):
        p = Scan(n)
        for i in [0, 1, (1 << n)-1, (1 << n)-2, 1 << (n-1)] + [rng.getrandbits(n) for _ in range(8)]:
            diagonal(p, i)
            runs += 1
    print(f"reply edges={edges}, accelerated diagonal cases={runs}")
    for n in range(3, 4097):
        p = Scan(n)
        assert p.start + p.g*p.group_cost + p.m == n*n
    for n in range(2, 65):
        D = n*n
        cur = 0
        for w in range(1, 2*n+1):
            cur += comb(D, w-1)
            q = n*(1+n.bit_length())
            assert cur*q**D <= q**(w-1)*(q+1)**D
    print("Budget checks through n=4096 and weighted binomial checks through n=64 passed.")


if __name__ == "__main__":
    main()
