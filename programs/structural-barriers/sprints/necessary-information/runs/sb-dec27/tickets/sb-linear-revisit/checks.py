"""Small exact controls for the gate, cut and suffix claims in proof.md.

Run from the checkout root. The gap tests use smaller distances to make
comparisons nonempty. The large-parameter implication is checked in Lean.
"""
from collections import Counter, defaultdict
from itertools import product
from subprocess import check_output


PIN = "cfcb649730801e2c954cecd8690e9dabe5a332f9"
PATH = "programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-repeat-threshold/checks.py"


def compiler():
    src = check_output(["git", "show", f"{PIN}:{PATH}"])
    ns = {"__name__": "pinned_digit"}
    exec(compile(src, PATH, "exec"), ns)
    return ns["Program"]


def interrupt(p):
    """Insert one ignored address test after the unique output-selecting cell.

    Rebuild in topological order. Use only the resulting gates and root.
    Each successful path has one extra probe, already budgeted below.
    """
    old, p.gates = p.gates, [0, 1]
    new = [0, 1]
    for wire, lo, hi in old[2:]:
        a, b = new[lo], new[hi]
        if wire >= 2*p.n and a != b:
            a, b = p.skip(0, a), p.skip(0, b)
        new.append(p.ask(wire, a, b))
    p.root = new[p.root]
    p.interrupted = True
    return p


def budget(p):
    return 2*p.n + 2*p.b + int(getattr(p, "interrupted", False))


def execute(p, x, i, table, flip=False):
    """Record uninterrupted runs with all entries, pasts and physical exits."""
    v, past, addresses = p.root, 0, Counter()
    runs = []
    while v > 1:
        wire, lo, hi = p.gates[v]
        if wire < 2*p.n:
            bit = ((x if wire % 2 == 0 else i) >> (p.n-1-wire//2)) & 1
            if flip and addresses[wire]:
                bit ^= 1
                flip = False
            addresses[wire] += 1
            v = hi if bit else lo
            continue
        before, row = past, []
        while v > 1 and p.gates[v][0] >= 2*p.n:
            wire, lo, hi = p.gates[v]
            cell = wire-2*p.n
            assert not (past >> cell) & 1
            row.append((cell, v))
            past |= 1 << cell
            v = hi if (table >> cell) & 1 else lo
        runs.append((before, row, v, past))
    return v, addresses, runs


def actual(p, x, i, table):
    out, counts, runs = execute(p, x, i, table)
    assert out == (int(x == i) & (table >> i))
    assert len(counts) == 2*p.n and counts.total() <= budget(p)
    assert runs[-1][3] == (1 << p.h)-1
    return runs


def exhaustive(make):
    total = 0
    for n in range(1, 4):
        for b in range(1, n+1):
            p = make(n, b)
            other = interrupt(make(n, b))
            for x, i, table in product(range(p.h), range(p.h), range(1 << p.h)):
                actual(p, x, i, table)
                actual(other, x, i, table)
                total += 2
    # An inconsistent walk can pass the second digit test on a mismatch.
    p = make(2, 2)
    assert actual(p, 0, 3, 15)[-1][3] == 15
    out, counts, runs = execute(p, 0, 3, 15, flip=True)
    assert out == 1 and runs[-1][3] == 8 and len(counts) == 3
    return total


def suffixes(p, table):
    # Gate numbers in this compiler decrease along every edge.
    info = []
    for v, gate in enumerate(p.gates):
        if v < 2 or gate[0] < 2*p.n:
            info.append((0, 0, v))
            continue
        wire, lo, hi = gate
        cell = wire-2*p.n
        length, cells, end = info[hi if (table >> cell) & 1 else lo]
        info.append((1+length, cells | (1 << cell), end))
    return info


def contract(pairs, H):
    # One time, all bands. Scale every weight by H for integer arithmetic.
    active = sum(1 << i for i in pairs)
    labels = {a & active for w, D, S in pairs.values() for a in (D, S)}
    cost = sum(w for w, D, S in pairs.values())
    assert cost <= 2*H*len(labels)
    steps = 0
    for i, (w, D, S) in sorted(pairs.items(), key=lambda x: -x[1][0]):
        if not (active >> i) & 1:
            continue
        erased = active & (D ^ S)
        assert (erased >> i) & 1 and erased.bit_count()*w <= 2*H
        active &= ~erased
        new = {a & active for a in labels}
        assert len(new) < len(labels)
        labels = new
        steps += 1
    assert active == 0
    return steps


def gap(p, info, paths, L, U, Q, H, stats):
    assert Q >= (budget(p) + 2)*L and H > Q
    assert Q & (Q-1) == H & (H-1) == 0
    J = (1 << p.h)-1
    for v, (length, _, _) in enumerate(info):
        if L <= length < U:
            J &= ~(1 << (p.gates[v][0]-2*p.n))
    E = {0, J}
    exits, segments, records = defaultdict(set), {}, {}
    for i, rows in enumerate(paths):
        last, after, stop = 0, None, None
        for j, (before, row, end, past) in enumerate(rows):
            length = len(row)
            if length < U:
                assert ((past ^ before) & J).bit_count() <= L
            else:
                exits[end].add(past)
                E.add(past & J)
            for t, (cell, v) in enumerate(row):
                left, cells, exit_gate = info[v]
                assert (left, cells, exit_gate) == (length-t, past ^ before, end)
                record = (v, before)
                assert records.setdefault(record, past) == past
                before |= 1 << cell
                if cell == i:
                    assert t == 0  # The digit compiler starts a fresh run at the target.
                    after = j
            if length >= U:
                if after is None:
                    last = j+1
                elif stop is None:
                    stop = j+1
        if not (J >> i) & 1:
            continue
        segment = rows[last:stop]
        D = (segment[-1][3] & ~segment[0][0]) & J
        cells = [(c, v) for _, row, _, _ in segment for c, v in row if (J >> c) & 1]
        assert D.bit_count() == len(cells) and (D >> i) & 1
        assert i in [c for c, _ in cells[:Q]]
        if stop is None:
            assert len(cells) <= Q
            stats["no later long run"] += 1
        if len(cells) >= H:
            if stop > after + 1:
                stats["short pivot before long run"] += 1
            segments[i] = (D, cells)
    assert len(exits)*U <= len(info)
    for end, pasts in exits.items():
        assert len(pasts) <= 1 << (budget(p)-2*p.n)
        stats["largest exit multiplicity"] = max(stats["largest exit multiplicity"], len(pasts))
    assert (len(E)-2)*U <= len(records)
    refs = {w & ~r for w in E for r in E}
    assert J.bit_count() - len(segments) <= sum(D.bit_count() for D in refs if D.bit_count() < H)
    times, labels = defaultdict(dict), defaultdict(set)
    for i, (D, cells) in segments.items():
        assert D in refs
        for ell in range(Q, H):
            d = 1 << (ell.bit_length()-1)
            v = cells[ell][1]
            S = info[v][1] & J
            assert S & ~D == 0 and (S >> i) & 1 == 0
            t = S.bit_count()
            assert t == D.bit_count()-ell and i not in times[t]
            times[t][i] = H//d, D, S
            labels[t].add(v)
    assert sum(map(len, labels.values())) == len(set().union(*labels.values()))
    work = sum(w for pairs in times.values() for w, D, S in pairs.values())
    bands = H.bit_length() - Q.bit_length()
    assert work == bands * H * len(segments)
    assert work <= 2*H*(len(info) + len(refs)*H)
    stats["targets"] += len(segments)
    stats["suffix pairs"] += sum(map(len, times.values()))
    stats["contractions"] += sum(contract(pairs, H) for pairs in times.values())
    stats["gap tests"] += 1


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    make = compiler()
    print("all inputs through three bits, both variants", exhaustive(make))
    stats = Counter()
    for n in (8, 9):
        for b in (1, 3, 5, n):
            for p in (make(n, b), interrupt(make(n, b))):
                for table in (0, (1 << p.h)-1, ((1 << p.h)-1)//3):
                    info = suffixes(p, table)
                    paths = [actual(p, i, i, table) for i in range(p.h)]
                    for L, U in ((1, 4), (1, 16), (2, 32), (1, 128)):
                        Q = 1 << ((budget(p)+2)*L-1).bit_length()
                        gap(p, info, paths, L, U, Q, max(p.h//2, 2*Q), stats)
    assert stats["largest exit multiplicity"] > 1 and stats["no later long run"] > 0
    assert stats["short pivot before long run"] > 0
    assert stats["targets"] > 0 and stats["contractions"] > 0
    print(dict(sorted(stats.items())))


if __name__ == "__main__":
    main()
