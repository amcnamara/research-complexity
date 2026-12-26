"""Recompute the proof tables and marked exterior on small exact circuits."""
from functools import cache
from itertools import product
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sn-pairs"))
from modes import small_source
from checks import Positive, compile_proofs, decide, profile
from compiler import supports


def forced(kind):
    c, root, keep, L, R, V = small_source(kind == "essential")
    if kind == "redundant":
        root = c.add("|", root, c.add("&", V, 1))
    cost, cols = decide(c, profile(c, root, keep), 4)
    assert cost == 1
    return c, root, keep, L, R, V, cols


def repeated():
    # Three choices each, exterior flags s,t,u, and guard-only labels i,j.
    c = Positive(11)
    L = c.add("&", c.fold("|", [2, 3, 4]), 1)
    R = c.add("&", c.fold("|", [5, 6, 7]), 1)
    V = c.add("&", L, R)
    root = c.fold("|", [c.add("&", V, 8), c.add("&", V, 9),
                        c.add("&", c.add("&", V, V), 10)])

    def keep(x):
        s, t = x & 64, x & 128
        return not (((s or t) and (x & (x >> 3) & 7))
                    or (s and x & 512) or (t and x & 1024))

    # s and t give the same prime at V. The u branch allows all pairs.
    return c, root, keep, L, R, V, set(c.gates)


def closure(n, terms):
    """Truth table of the upward closure, indexed by the raw word."""
    row = bytearray(1 << n)
    for a in terms:
        row[a] = 1
    for i in range(n):
        bit = 1 << i
        for a in range(1 << n):
            if a & bit:
                row[a] |= row[a ^ bit]
    return row


def compile_marked(src, root, keep, cols, V):
    found = []

    def hole(c, v, d, _l, _r, missing):
        assert v == V and missing > 0
        target = c.add("&", 1, 1)  # reserve a distinct formal input
        found.append((target, d))
        return target

    j, output, tables, w = compile_proofs(src, root, keep, cols, repair=hole)
    (b, T), = found
    marked = Positive(src.n)
    unrestricted = list(range(src.n + 2))
    marks = [0] * (src.n + 2)
    # Independently track the exact number of formal leaves in proofs.
    counts = [set(), {(0, 0)}] + [{(1 << i, 0)} for i in range(src.n)]
    for gate, (op, a, c) in j.gates.items():
        if gate == b:
            unrestricted.append(1)
            marks.append(1)
            counts.append({(0, 1)})
            continue
        u, v = unrestricted[a], unrestricted[c]
        p, q = marks[a], marks[c]
        unrestricted.append(marked.add(op, u, v))
        if op == "&":
            marks.append(marked.add("|", marked.add("&", p, v), marked.add("&", u, q)))
            counts.append({(x | y, r + s) for (x, r), (y, s) in product(counts[a], counts[c])})
        else:
            marks.append(marked.add("|", p, q))
            counts.append(counts[a] | counts[c])
    marked_root = marks[output]
    ep = supports(marked, marked_root)[0][marked_root]
    assert ep == {e for e, k in counts[output] if k}
    j0 = {e for e, k in counts[output] if not k}
    return marked, marked_root, ep, j0, counts[output], T, tables, w


def tagged(src, root, keep, V, w):
    """Project every supply to raw labels and the set of modes used."""
    c = Positive(src.n + 2)
    branch = c.add("|", src.n + 2, src.n + 3)
    wire = [0, branch] + [c.add("&", i, branch) for i in range(2, src.n + 2)]
    for op, a, b in src.gates.values():
        wire.append(c.add(op, wire[a], wire[b]))
    mask = (1 << src.n) - 1
    counts = profile(c, wire[root], lambda x: x >> src.n != 3 and keep(x & mask))
    return counts[wire[V]], decide(c, counts, 2 * w)[0]


def rebuild(src, L, R, cols, marked, marked_root, tables, keep, g0):
    """Build the high cofactor of (9) except its wholly rejected private branch."""
    n = src.n

    def cone(v):
        if v not in src.gates:
            return set()
        _, l, r = src.gates[v]
        return {v} | cone(l) | cone(r)

    cones = [cone(L), cone(R)]
    taps = [(side, v, t) for side, part in enumerate(cones) for v in sorted(part & cols)
            for t in tables[v].c]
    taps += [(side, None, t) for side, v in enumerate((L, R)) for t in tables[v].c]
    out = Positive(2 * n + 2 + len(taps))
    flags = [2 * n + 2, 2 * n + 3]
    y = [0, 1] + list(range(n + 2, 2 * n + 2))
    for op, a, b in marked.gates.values():
        y.append(out.add(op, y[a], y[b]))
    copies = []
    inherited = set()
    for part in cones:
        wire = {i: i for i in range(n + 2)}
        for v in sorted(part):
            op, a, b = src.gates[v]
            wire[v] = out.add(op, wire[a], wire[b])
            if v in cols:
                inherited.add(wire[v])
        copies.append(wire)
    before = len(out.gates)
    U = out.fold("&", [copies[0][L], y[marked_root], flags[0], 1])
    Rtop = out.add("&", copies[1][R], flags[1])
    V = out.add("&", U, Rtop)
    copies[0][None], copies[1][None] = U, Rtop
    terms = [V]
    for i, (side, v, _) in enumerate(taps):
        p = 2 * n + 4 + i
        terms.extend([out.add("&", p, copies[side][v]), p])
    root = out.fold("|", terms)
    inherited.update(list(out.gates)[before:])
    mask = (1 << n) - 1

    @cache
    def accept(word):
        x, exterior = word & mask, (word >> n) & mask
        if (word >> (2 * n)) & 3 == 3 and g0(x, exterior):
            return False
        probes = word >> (2 * n + 2)
        while probes:
            bit = probes & -probes
            if not keep(taps[bit.bit_length() - 1][2] | x):
                return False
            probes ^= bit
        return True

    return out, root, accept, V, U, Rtop, inherited, len(taps)


def inspect(kind, case):
    src, root, keep, L, R, V, cols = case
    n = src.n
    marked, output, ep, j0, uses, T, tables, w = compile_marked(src, root, keep, cols, V)
    maximum = max(k for _, k in uses)
    old = supports(src, root)[0]
    a_set = {p | q for p in old[L] for q in old[R]}
    for e in ep:
        assert all(a | e in old[root] for a in a_set)
    high = closure(n, old[root])
    truth = closure(n, (p for p in old[root] if keep(p)))
    zero, exterior = closure(n, j0), closure(n, ep)
    main = closure(n, a_set)
    m = closure(n, (a for a in a_set if keep(T | a)))
    bad = closure(n, (a for a in a_set if not keep(T | a)))
    # Every positive source term reads the NOT. Add G times the positive
    # accepted-support DNF as a private branch to complete the total circuit.
    c0 = bytearray(x0 or (fx and not keep(x)) for x, (x0, fx) in enumerate(zip(zero, truth)))

    def g0(x, y):
        return not keep(x | y) or (not keep(T | x) and c0[x | y])

    def test(x, y):
        d = x | y
        if main[x] and exterior[y]:
            assert high[d] and (c0[d] or not g0(x, y)) == truth[d]
            return truth[d]
        return False

    for x in range(1 << n):
        assert truth[x] == (truth[x] if not keep(x) else high[x])
        assert truth[x] == (c0[x] or (exterior[x] and m[x]))
        assert truth[x] == (c0[x] or test(x, x))
        if keep(x) and high[x] and bad[x]:
            assert zero[x]
    disputes = 0
    for a, e in product(a_set, ep):
        assert g0(a, e) == (not keep(T | a))
        disputes += int(keep(a | e) != keep(T | a))

    if kind == "repeated":
        # K x K leaves only u. K x full or full x K also contributes
        # the nine possible sibling pairs to the exterior.
        assert maximum == 2 and T in (64, 128)
        assert ep == {64, 128, 256} | {256 | a for a in a_set}
        assert disputes == 30
        other = T ^ (64 | 128)
        partial = 512 if T == 64 else 1024
        x = 1 | 16 | partial
        assert test(x, other) and not c0[x | other] and not keep(T | x)
        # Distinct data and exterior inputs, all words with both flags on.
        for x in range(1 << n):
            for y in range(1 << n):
                test(x, y)
    elif kind == "essential":
        assert ep == {1 << 16} and truth[3 | 80 | (1 << 16)] and not truth[3 | 80]
    else:
        assert ep == {0}
    c, top, accept, v, u, r, newcols, probes = rebuild(
        src, L, R, cols, marked, output, tables, keep, g0)
    counts = profile(c, top, accept)
    assert all(row[int(i in newcols)] <= w for i, row in counts.items())
    assert all(i in newcols or (a not in newcols and b not in newcols)
               for i, (_, a, b) in c.gates.items())
    misses = sum(counts[i][2] for i, (op, a, b) in c.gates.items()
                 if op == "&" and a in newcols and b in newcols)
    assert misses == 1 and counts[v] == (1, 1, 1)
    assert counts[u][1] == len(tables[L].c) and counts[r][1] == len(tables[R].c)
    before = tagged(src, root, keep, V, w)
    after = tagged(c, top, accept, v, w)
    assert after[0] == (1, 1, 1)
    if kind != "repeated":
        assert before == ((2, 2, 2), 2) and after[1] == 1
        assert decide(c, counts, w)[0] == 1
    print(kind, "n,w", n, w, "max holes", maximum, "T", T, "probes", probes,
          "guard disagreements", disputes, "tagged (profile, minimum)", before, "->", after)


if __name__ == "__main__":
    for name in ("essential", "redundant"):
        inspect(name, forced(name))
    inspect("repeated", repeated())
