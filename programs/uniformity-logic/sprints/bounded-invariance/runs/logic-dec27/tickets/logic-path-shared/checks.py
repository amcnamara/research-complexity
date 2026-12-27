"""Exact controls for weighted paired orders and ordinary path disagreement."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import sys

import shared as S
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-path-adaptive"))
from coupling import orbits, reference


def budgets():
    for u in range(2, 65):
        p = S.design(u)
        V, N = p.orders, p.graphs
        assert V == factorial(p.vertices) and N <= factorial(p.vertices-3) < (p.vertices-3)*N
        assert p.vertices >= 2*u+3 and V % (p.slots*factorial(u)) == 0
        assert p.slots % (1 << p.bits) == 0 and p.bits >= S.degree(u).bit_length()
        assert 0 < p.active <= V
        start = p.active
        for i, (a, n) in enumerate(p.tails):
            assert a == start and V % n == 0 and n > 0
            start += n
            if u > 16 and i not in (0, p.tail_count//2, p.tail_count-1):
                continue
            for rank in (a, a+n-1):
                assert p.addresses(rank) == ()
                assert p.mate(rank, 0) == a and p.mate(rank, V-1) == a+n-1
        assert start == V and p.tail_count <= p.vertices*(p.vertices-1)//2
        b = S.valuation(V//factorial(u))
        target = (V//N).bit_length()-u.bit_length()
        if p.vertices >= 3*u and (p.vertices-u)//2-1 >= target:
            assert p.bits == target <= b
            assert V-p.active < N << target
            assert u*(V-p.active) < 2*V
        assert 0 <= p.error_bound() < 1
    print("sizes 2..64, factorial divisors, tail borders and strict error certificates")


def exhaustive_two():
    p = S.design(2)
    V = p.orders
    groups = defaultdict(list)
    pairs = {}
    examples = (1 << 1, sum(z << i for i, z in enumerate(reference(2))),
                sum((i.bit_count() % 2) << i for i in range(16)))
    for r in range(V):
        groups[p.part(r)].append(r)
        pairs[r] = p.addresses(r)
        arcs = S.ordered_path(2, r)
        assert S.locate(7, arcs) == (2, r)
        for table in examples:
            reads = []

            def source(u, x):
                assert u == 2
                reads.append(x)
                return (table >> x) & 1

            out = S.evaluate(7, arcs, source)
            assert tuple(reads) == pairs[r] and len(reads) <= 2
            assert out == (len({(table >> x) & 1 for x in reads}) == 2)
    assert S.evaluate(7, [(1, 2)]*6, None) == 0
    assert S.evaluate(6, [(i, i+1) for i in range(1, 6)], None) == 0

    data = []
    for ranks in groups.values():
        r = ranks[0]
        assert p.weight(r) == Q(len(ranks), V)
        # The mate law depends on r only through the part.
        sample = Counter(p.mate(r, fresh) for fresh in range(V))
        assert set(sample) == set(ranks) and set(sample.values()) == {V//len(ranks)}
        data.append((len(ranks), Counter(pairs[i] for i in ranks if pairs[i])))
    assert sum((p.weight(rs[0]) for rs in groups.values()), Q(0)) == 1
    source_pairs = [g for g in orbits(2) if len(g) == 2]

    def xor(table, a, b):
        return ((table >> a) ^ (table >> b)) & 1

    zero = 0
    for table in range(1 << 16):
        delta = Q(sum(xor(table, a, b) for a, b in source_pairs), 16)
        diffs = accepts = 0
        for k, comparisons in data:
            hits = sum(count*xor(table, a, b) for (a, b), count in comparisons.items())
            accepts += hits
            diffs += 2*hits*(k-hits)*(V//k)
        D = Q(diffs, V*V)
        assert D == Q(p.active, V)*delta
        assert (0 < accepts < V) == (delta > 0)
        zero += int(not delta)
    assert zero == 1024 and len(groups) == 11 and Q(p.active, V) == Q(8, 9)
    print(f"{V} paths, {len(groups)} parts, all 65536 tables, {zero} invariant, ratio 8/9")


def all_orbits_three():
    """All orders. A near half-cut on every orbit, a defect and an invariant control."""
    p = S.design(3)
    gs = list(orbits(3))
    near = reference(3)
    assert all(sum(near[x] for x in g) == len(g)//2 for g in gs)
    defect = next(g[0] for g in gs if len(g) == 6)
    sparse = [int(x == defect) for x in range(p.graphs)]
    parity = [x.bit_count() % 2 for x in range(p.graphs)]
    keys = [p.part(x*p.slots) for x in range(p.graphs)]
    assert len(set(keys)) == len(gs) == 104
    for g in gs:
        assert all(keys[x] == keys[g[0]] and keys[x][1].size == len(g) for x in g)
    rows = defaultdict(Counter)
    for r in range(p.orders):
        if r >= p.active:
            assert p.addresses(r) == ()
            continue
        key = keys[r//p.slots]
        a, b = p.addresses(r)
        assert a == key[1].rep and keys[b] == key
        rows[key][a, b] += 1
    assert sum(sum(row.values()) for row in rows.values()) == p.active
    beta = Q(p.active, p.orders)
    for label, f in (("half", near), ("defect", sparse), ("parity", parity)):
        delta = sum(Q(2*t*(len(g)-t), len(g)*p.graphs)
                    for g in gs for t in [sum(f[x] for x in g)])
        D, ordinary_hits, raw_hits = Q(0), 0, 0
        for key, counts in rows.items():
            n = sum(counts.values())
            assert n == key[1].size*p.slots
            h = sum(k*(f[a] ^ f[b]) for (a, b), k in counts.items())
            raw = sum(k*f[b] for (a, b), k in counts.items())
            assert raw*(n-raw) == h*(n-h)
            D += Q(2*h*(n-h), n*p.orders)
            ordinary_hits += h
            raw_hits += raw
        assert D == beta*delta
        assert (0 < ordinary_hits < p.orders) == (delta > 0)
        if label == "parity":
            assert ordinary_hits == 0 and 0 < raw_hits < p.active
        print(f"u=3 {label}, Delta={delta}, D={D}, hits={ordinary_hits}, leaf alone={raw_hits}")


def split_orbit():
    # Only the orbit with a single loop is allowed to vary. All other bits are 0.
    p = S.design(8)
    orbit = tuple(1 << (9*i) for i in range(8))
    cells = defaultdict(list)
    for i, x in enumerate(orbit):
        cells[S.cell(8, x)].append(i)
    assert sorted(map(len, cells.values())) == [1, 1, 1, 1, 4]
    B = 1 << p.bits
    index = {x: i for i, x in enumerate(orbit)}
    runs = [Counter(index[S.move(8, x, p.bits, s)] for s in range(B)) for x in orbit]
    assert all(sum(row[i] for row in runs) == B for i in range(8))
    weights = {}
    for cell, indices in cells.items():
        r = p.slots*orbit[indices[0]]
        weights[cell] = p.weight(r)
        assert p.part(r) == ("cell", cell)
        for fresh in (0, p.orders-1, p.slots, p.slots*2):
            t = p.mate(r, fresh)
            assert p.part(t) == p.part(r)
            rep, leaf = p.addresses(t)
            assert rep == cell.rep and leaf in orbit

    rates = []
    for mask in range(1 << 8):
        ones = [i for i in range(8) if mask & (1 << i)]
        delta = Q(2*len(ones)*(8-len(ones)), 8*p.graphs)
        D = energy = Q(0)
        for cell, indices in cells.items():
            mass = weights[cell]
            mean = Q(sum(runs[i][j] for i in indices for j in ones), B*cell.size)
            hit = 1-mean if index[cell.rep] in ones else mean
            D += 2*mass*hit*(1-hit)
            energy += cell.size*(mean-Q(len(ones), 8))**2
        assert D == Q(p.active, p.orders)*(delta-2*energy/p.graphs)
        assert (D == 0) == (delta == 0)
        if delta:
            ratio = D/delta
            assert 1-p.error_bound() <= ratio <= Q(p.active, p.orders)
            rates.append(ratio)
    assert len(set(rates)) > 1
    print("8-vertex single-loop orbit, 256 tables, D/Delta range", min(rates), max(rates))
    print("one defect", rates[0], "balanced", rates[14])


if __name__ == "__main__":
    budgets()
    exhaustive_two()
    all_orbits_three()
    split_orbit()
