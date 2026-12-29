"""Finite identity checks for traces.md. Requires z3 on PATH.

Compare the mutual-edge equations on two unrestricted words with a literal
edge list. Only the synthetic fixtures below are used. No input instance.
"""

from collections import Counter
from itertools import pairwise
import re
import subprocess


def term(op, *args):
    if all(type(a) is bool for a in args):
        return {"=": lambda x, y: x == y, "xor": lambda x, y: x != y,
                "and": lambda x, y: x and y, "or": lambda x, y: x or y}[op](*args)
    return f"({op} {' '.join(args)})"


def neg(a):
    return f"(not {a})"


def both(*args):
    return f"(and {' '.join(args)})"


def either(*args):
    return f"(or {' '.join(args)})"


def mux(test, yes, no):
    return f"(ite {test} {yes} {no})"


def same(xs, ys):
    return both(*(term("=", x, y) for x, y in zip(xs, ys, strict=True)))


def literal(bits):
    return ["true" if b else "false" for b in bits]


def bits(x, n):
    return [bool(x & (1 << j)) for j in reversed(range(n))]


H, F, R = [False, False], [True, False], [False, True]


def check(name, s, p, label_name, kind):
    n = len(s).bit_length() - 1
    assert len(s) == len(p) == 1 << n
    assert p[0] == p[s[0]] == 0 and s[0] != 0
    gates, depth = [], [0] * n

    def gate(op, a, b):
        gates.append((op, a, b))
        depth.append(1 + max(depth[a], depth[b]))
        return len(depth) - 1

    inputs = list(range(n))
    one = gate("=", 0, 0)
    zero = gate("xor", 0, 0)

    def invert(a):
        return gate("xor", a, one)

    def pins(x, forward):
        a = x[0]
        if kind == "single":
            return [one if forward else zero]
        b = x[1]
        if kind == "detached":
            return [a, one if forward else zero]
        if kind == "alias":
            return [one, one] if forward else [zero, zero]
        if kind == "loops":
            return [a, gate("or", invert(a), b) if forward else gate("and", a, b)]
        assert kind == "cycle"
        return [a, invert(gate("and", a, b)) if forward else gate("and", a, invert(b))]

    def conjunction(indices):
        acc = indices[0]
        for x in indices[1:]:
            acc = gate("and", acc, x)
        return acc

    def match(xs):
        return conjunction([gate("=", j, x) for j, x in enumerate(xs)])

    S, P = pins(inputs, True), pins(inputs, False)
    out, inc = match(pins(S, False)), match(pins(P, True))
    at_zero = match([zero] * n)
    label = {"one": one, "zero": zero, "first": 0, "opposite": invert(0)}[label_name]
    ell = gate("and", label, invert(at_zero))
    gate("and", invert(invert(invert(one))), one)  # unused gates in full traces
    h, d = len(depth), max(depth) + 1  # number of wires and clock bits

    def trace(x):
        a = bits(x, n)
        for op, i, j in gates:
            a.append(term(op, a[i], a[j]))
        assert [a[i] for i in S] == bits(s[x], n)
        assert [a[i] for i in P] == bits(p[x], n)
        assert (a[out], a[inc]) == (p[s[x]] == x, s[p[x]] == x)
        return a

    traces = [trace(x) for x in range(len(s))]
    blank, empty = [False] * h, [False] * d
    mask = H + empty + traces[0] + blank
    first = 2 + d + ell
    assert not mask[first] and not any(traces[0][:n])

    def permute(a):
        return [a[first]] + a[:first] + a[first + 1:]

    def unpack(a):
        original = a[1:first + 1] + a[:1] + a[first + 1:]
        return [neg(v) if flip else v for v, flip in zip(original, mask)] + original[len(mask):]

    def pack(a):
        return permute([neg(v) if flip else v for v, flip in zip(a, mask)] + a[len(mask):])

    # Specify every output equation on raw words, then apply the coordinate change.
    def equations(word, forward):
        a = unpack(word)
        f, r = a[:2]
        home = both(neg(f), neg(r))
        fw, rv = both(f, neg(r)), both(r, neg(f))
        c = a[2:2 + d]
        left, right = a[2 + d:2 + d + h], a[2 + d + h:len(mask)]
        up, down = ["true"] + c[:-1], c[1:] + ["false"]

        def value(side, other, refs, j):
            if j < n:
                return other[refs[j]]
            op, u, v = gates[j - n]
            return term(op, side[u], side[v])

        tests = [neg(both(f, r)), neg(both(home, c[0])),
                 either(neg(fw), left[out]), either(neg(rv), right[inc])]
        tests += [either(a0, neg(a1)) for a0, a1 in pairwise(c)]

        if forward:
            data = [either(both(home, left[out]), both(fw, neg(c[-1]))),
                    either(both(fw, c[-1]), both(rv, c[0]))]
        else:
            data = [either(both(rv, c[-1]), both(fw, c[0])),
                    either(both(home, left[inc]), both(rv, neg(c[-1])))]
        grow, shrink = (fw, rv) if forward else (rv, fw)
        data += [mux(grow, u, both(shrink, v)) for u, v in zip(up, down)]
        new_left, new_right = [], []
        for j, k in enumerate(depth):
            l, b = left[j], right[j]
            vl = value(left, right, P, j)
            vr = value(right, left, S, j)
            full_l = "true" if j < n else term("=", l, vl)
            full_r = "true" if j < n else term("=", b, vr)
            tests += [mux(rv, term("=", l, both(c[k], vl)), full_l),
                      mux(home, neg(b), mux(fw, term("=", b, both(c[k], vr)), full_r))]
            if forward:
                new_left.append(mux(rv, mux(c[0], both(down[k], vl), b), l))
                new_right.append(mux(fw, mux(c[-1], b, both(up[k], vr)), both(rv, c[0], b)))
            else:
                new_left.append(mux(rv, mux(c[-1], l, both(up[k], vl)),
                                    both(neg(both(home, left[inc])), l)))
                new_right.append(mux(home, both(left[inc], l),
                                     mux(fw, both(down[k], vr), b)))
        data += new_left + new_right
        tail = a[len(mask):]
        if not tail:
            return len(tests)
        assert len(tail) == 3 * len(tests)
        for i, test in enumerate(tests):
            x, u, v = tail[3*i:3*i+3]
            data += [neg(test), both(x, neg(v)), u]
        return pack(data)

    count = equations(["false"] * len(mask), True)
    padding = [False] * (3 * count)
    width = len(mask) + len(padding)

    def encode(raw):
        return tuple(permute([u != v for u, v in zip(raw, mask, strict=True)]) + padding)

    hubs = [encode(H + empty + a + blank) for a in traces]
    assert not any(hubs[0]) and len(set(hubs)) == len(hubs)

    # Independent reference uses the listed proposals, not the local update rules.
    edges = set()
    for x, y in enumerate(s):
        if p[y] != x:
            if s[p[x]] != x:
                edges.add((hubs[x], hubs[x]))  # both original ports absent
            continue
        path = [hubs[x]]
        for j in range(-1, d):
            clock = [k <= j for k in range(d)]
            path.append(encode(F + clock + traces[x] +
                               [v and k <= j for v, k in zip(traces[y], depth)]))
        for j in reversed(range(-1, d)):
            clock = [k <= j for k in range(d)]
            path.append(encode(R + clock + [v and k <= j for v, k in zip(traces[x], depth)]
                               + traces[y]))
        path.append(hubs[y])
        assert len(path) - 1 == 2 * d + 3
        edges.update(pairwise(path))
        if x == 0:
            first_step = path[1]

    assert first_step != hubs[0]
    incoming = Counter(y for _, y in edges)
    outgoing = Counter(x for x, _ in edges)
    assert max(incoming.values()) == max(outgoing.values()) == 1
    expected = {}
    for x in range(1, len(s)):
        i, o = s[p[x]] == x, p[s[x]] == x
        if i != o:
            assert hubs[x][0] == bool(LABEL_VALUES[label_name](x, n))
            expected[hubs[x]] = (int(i), int(o))
    assert expected == {v: (incoming[v], outgoing[v]) for v in incoming.keys() | outgoing.keys()
                        if v != hubs[0] and incoming[v] != outgoing[v]}

    x, y = [[f"{letter}{j}" for j in range(width)] for letter in "xy"]
    sx, py = equations(x, True), equations(y, False)
    kmax = max(len(set(re.findall(r"[xy][0-9]+", e))) for e in sx + py)
    assert kmax <= 12
    actual = both(same(y, sx), same(x, py))
    listed = either(*(both(same(x, literal(u)), same(y, literal(v))) for u, v in sorted(edges)))
    zero_word = literal(hubs[0])
    bad_source = neg(both(same(equations(zero_word, False), zero_word),
                          same(equations(zero_word, True), literal(first_step)),
                          same(equations(literal(first_step), False), zero_word)))
    diff = either(bad_source, term("xor", actual, listed))
    query = ["(set-logic QF_UF)"] + [f"(declare-const {v} Bool)" for v in x + y]
    query += ["(push)", f"(assert {diff})", "(check-sat)", "(pop)"]
    results = ["unsat"]
    if name == "one":
        # Disable just the last left-wire test. A wrong unused gate bit
        # copied through H -> F should now give an extra mutual edge.
        position = len(mask) + 3 * (count - 2)
        sx[position] = py[position] = "false"
        mutant = both(same(y, sx), same(x, py), neg(listed))
        query += [f"(assert {mutant})", "(check-sat)"]
        results.append("sat")
    run = subprocess.run(["z3", "-in"], input="\n".join(query), capture_output=True,
                         text=True, timeout=60, check=True)
    assert run.stdout.split() == results, (name, run.stdout, run.stderr)
    print(name, width, kmax, len(edges), len(expected), results[0])
    if len(results) > 1:
        print("  Extra edge with the last left-wire test disabled:", results[1])


LABEL_VALUES = {
    "one": lambda x, n: 1,
    "zero": lambda x, n: 0,
    "first": lambda x, n: x >> (n - 1),
    "opposite": lambda x, n: 1 - (x >> (n - 1)),
}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    print("case width max-support edges answers mismatch")
    for label in ("one", "opposite", "first", "zero"):
        check(label, [1, 1], [0, 0], label, "single")
    check("detached", [1, 1, 3, 3], [0, 0, 2, 2], "opposite", "detached")
    check("alias", [3, 3, 3, 3], [0, 0, 0, 0], "one", "alias")
    check("loops", [1, 1, 2, 3], [0, 0, 2, 3], "first", "loops")
    check("cycle", [1, 1, 3, 2], [0, 0, 3, 2], "one", "cycle")
