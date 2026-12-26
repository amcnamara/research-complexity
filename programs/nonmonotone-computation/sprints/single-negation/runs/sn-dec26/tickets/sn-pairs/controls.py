"""Actual wire substitutions and a down-set control for repair.md."""
from checks import Positive, build_repair, compile_proofs, pack, threshold


def rename(src, root, pairs):
    # One fresh contiguous index per disjoint pair, the rest in order.
    mapping = {old: new for new, pair in enumerate(pairs) for old in pair}
    assert len(mapping) == 2*len(pairs)
    n = len(pairs)
    for i in range(src.n):
        if i not in mapping:
            mapping[i] = n
            n += 1
    assert n == src.n-len(pairs)
    wire = {0: 0, 1: 1} | {i+2: mapping[i]+2 for i in range(src.n)}
    out = Positive(n)
    for v, (op, p, q) in src.gates.items():
        wire[v] = out.add(op, wire[p], wire[q])
    assert len(out.gates) == len(src.gates)
    return out, wire[root], [mapping[i] for i in range(src.n)]


def compare(src, root, pairs, formula):
    out, target, indices = rename(src, root, pairs)
    low = min(out.n, 12)
    count = 1 << low
    ones = (1 << count)-1
    bits = pack(range(count), low)
    for base in range(0, 1 << out.n, count):
        vals = bits + [ones if base >> i & 1 else 0 for i in range(low, out.n)]
        original = [vals[i] for i in indices]
        assert out.evaluate(vals, ones)[target] == formula(original, ones)
    print("pairs", len(pairs), "positive gates", len(out.gates), "words", 1 << out.n)


def bank():
    # The columns of OR_3 on each side accept two of three singleton choices.
    old = Positive(6)
    l = old.fold("|", [2, 3, 4])
    r = old.fold("|", [5, 6, 7])
    root = old.add("&", l, r)

    def keep(a):
        return not a & (a >> 3) & 7

    def point(c, z, neg):
        unequal = c.fold("|", [c.add("&", z[i], neg[3+i]) for i in range(3)])
        return c.add("&", threshold(c, z, 4), unequal)

    def patch(c, gate, d, left, right, missing):
        assert (gate, d, missing) == (root, 0, 6)
        xs = [left.bits[1 << (i+3)] for i in range(3)]
        ys = [right.bits[1 << i] for i in range(3)]
        return build_repair(c, xs+ys, 4, 4, point)

    pos, j, _, width = compile_proofs(old, root, keep, set(old.gates), repair=patch)
    assert width == 3
    src = Positive(22)
    x, a, b = (list(range(2+i, 8+i)) for i in (0, 6, 12))
    o0, o1, z0, z1 = range(20, 24)
    p = src.add("&", src.add("|", o0, z0), src.add("|", o1, z1))
    q = src.add("&", o0, o1)
    select = src.add("|", q, src.add("&", p, src.fold("&", a)))
    wires = [0, 1] + [src.add("|", xi, src.add("&", q, bi)) for xi, bi in zip(x, b)]
    for v, (op, u, t) in pos.gates.items():
        assert v == len(wires)
        wires.append(src.add(op, wires[u], wires[t]))
    answer = src.add("&", select, wires[j])

    def expected(vals, ones):
        o, oo, z, zz = vals[18:]
        conflict = o & oo
        occupied = (o | z) & (oo | zz)
        for marker in vals[6:12]:
            occupied &= marker
        u = [a | (conflict & b) for a, b in zip(vals[:6], vals[12:18])]
        good = 0
        for i in range(3):
            for k in range(3):
                if i != k:
                    good |= u[i] & u[3+k]
        return (occupied | conflict) & good

    pairs = [(6+i, 12+i) for i in range(6)]
    for mask in (pairs[:1], pairs):
        compare(src, answer, mask, expected)


def reversed_guard():
    n = 6
    edges = set()
    for order in (range(n), (0, 2, 5, 1, 4, 3)):
        edges.update(tuple(sorted(uv)) for uv in zip(order, order[1:]))
    c = Positive(2*n)
    z, o = list(range(2, 2+n)), list(range(2+n, 2+2*n))
    d = c.fold("&", [c.add("|", a, b) for a, b in zip(z, o)])
    collision = c.fold("|", [c.add("&", a, b) for a, b in zip(z, o)])
    edge = c.fold("|", [c.add("&", o[i], o[j]) for i, j in edges])
    root = c.add("&", d, c.add("|", collision, edge))

    def expected(vals, ones):
        d, collision, g = ones, 0, ones
        for i in range(n):
            d &= vals[i] | vals[n+i]
            collision |= vals[i] & vals[n+i]
        for i, j in edges:
            g &= vals[i] | vals[j]
        return d & (collision | (ones ^ g))

    for pairs in ([(0, 1)], [(0, 1), (2, 10), (6, 7), (3, 9)]):
        compare(c, root, pairs, expected)


def invalid_subword():
    # Only valid true word 1001, only rejecting union 0111, r=2, b=3.
    # The bad point test additionally accepts 0011 strictly below the reject.
    for malformed in (False, True):
        c = Positive(4)

        def point(c, z, neg):
            terms = [c.add("&", z[0], z[3])]
            if malformed:
                terms.append(c.fold("&", [z[0], z[1], neg[2], neg[3]]))
            return c.fold("|", terms)

        wire = build_repair(c, list(range(2, 6)), 2, 3, point)
        ans = c.evaluate(pack([9, 7], 4), 3)[wire]
        assert ans == (3 if malformed else 1)
    print("malformed acceptance below rejecting union changes repair on 0111")


def duplicate_context():
    # Factor out selector-internal choices. A support at an old gate records
    # just its old labels plus the set of modes used. Test an old column
    # with a bare representative and a sibling representative of equal support.
    from modes import small_source
    from checks import profile, decide
    old, root, keep, l, r, joint = small_source(False)
    extra = old.add("&", joint, 1)
    top = old.add("|", root, extra)
    original = profile(old, top, keep)
    assert original[joint] == (1, 1, 1) and decide(old, original, 4)[0] == 1

    src = Positive(old.n+2)
    flag = src.add("|", 2+old.n, 3+old.n)
    wires = {0: 0, 1: flag}
    for i in range(2, old.n+2):
        wires[i] = src.add("&", flag, i)
    for g, (op, i, j) in old.gates.items():
        wires[g] = src.add(op, wires[i], wires[j])

    def pure(word):
        return word >> old.n != 3 and keep(word & ((1 << old.n)-1))

    counts = profile(src, wires[top], pure)
    assert counts[wires[joint]] == (2, 2, 2)
    assert all(counts[wires[g]] == (12, 8, 0) for g in (l, r))
    assert decide(src, counts, 8)[0] == 2
    print("both a bare and an equal sibling column", counts[wires[joint]])


if __name__ == "__main__":
    bank()
    reversed_guard()
    invalid_subword()
    duplicate_context()
