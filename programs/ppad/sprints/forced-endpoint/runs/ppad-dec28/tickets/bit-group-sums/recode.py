"""A dense, invertible change to actual repeated-read histories, with pin counts."""
from collections import Counter
from itertools import product
from math import isqrt
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "bit-short-fields"))
from read_tests import bank, bits, bitonic, odd_even, check, reference, Probe


def order(t):
    p, b = t.m, isqrt(t.m)
    assert p == b*b and b % 2 == 0
    _, _, _, _, scan, _ = t.banks[0]
    positions, ix = [], 0
    for a in range(p):
        positions.append(scan[ix] - t.first - p)
        ix += 1 + 2 * (a % b < b//2)
    assert ix == 2*p
    lead = [positions[g*b+j] for j in range(b) for g in range(b)]
    other = sorted(set(range(len(t.rules))) - set(lead))
    assert len(other) == len(t.rules) - p
    return lead + other


def encode(t, perm, r):
    p, start = t.m, t.n+t.m
    fields = [r[start+j] for j in perm]
    for i in range(1, p):
        fields[i] ^= fields[i-1]
    for i in range(len(fields)):
        if i < p//2 or i >= p:
            fields[i] ^= fields[p-1]
    return r[:start] + fields + r[-p:]


def undo(t, perm, e, xor):
    p = t.m
    y = [xor(x, e[p-1]) if i < p//2 or i >= p else x for i, x in enumerate(e)]
    raw = [None] * len(y)
    for i, a in enumerate(perm):
        raw[a] = xor(y[i-1], y[i]) if 0 < i < p else y[i]
    return raw


def verifier(t, perm, split=False):
    p, start = t.m, t.first+t.m
    g = Probe(t.n+t.length+p)
    e = list(range(start, start+len(perm)))
    fields = undo(t, perm, e, lambda a, b: g.neg(g.same(a, b)))
    pins = list(range(start)) + fields
    clauses = [g.same(target, rule(g, pins)) for target, rule in zip(fields, t.rules, strict=True)]
    for j, pin in enumerate(t.answers):
        bit = g.neg(pins[pin]) if split and j == 0 else pins[pin]
        clauses.append(g.same(bit, len(pins)+j))
    ok = g.all(*clauses)
    uses, levels = Counter([ok]), [0]*g.start
    for _, pred in g.gates:
        uses.update(pred)
        levels.append(1+max(levels[j] for j in pred))
    return (g, ok), (levels[ok], sum(uses.values()), max(uses.values()))


def flip(r, j):
    s = r.copy()
    s[j] ^= 1
    return s


def balanced(b, rng):
    high = list(range(b))*(b//2)
    names = []
    for _ in range(2):
        low = [rng.sample(range(b//2), b//2) for _ in range(b)]
        names.extend(g*b + low[g].pop() for g in rng.sample(high, len(high)))
    assert Counter(names) == {g*b+j: 2 for g in range(b) for j in range(b//2)}
    return names


def test(route, p):
    b, rng = isqrt(p), Random(729)
    t = bank(p, route)
    perm = order(t)
    circuit, cost = verifier(t, perm)
    split, splitcost = verifier(t, perm, True)
    start = t.n+p
    counts = Counter()

    def history(names, x):
        r = reference(t, names, x)
        e = encode(t, perm, r)
        assert undo(t, perm, e[start:-p], int.__xor__) == r[start:-p]
        return e

    def batch(tag, rows, valid, use=circuit):
        check(*use, rows, [valid]*len(rows))
        counts[tag] += len(rows)

    if p == 4:
        for names in product(range(p), repeat=p):
            rows = [history(names, bits(x, p)) for x in range(1 << p)]
            batch("all_small", rows, True)
            batch("false_small", [flip(r, len(r)-p) for r in rows], False)
            batch("stale", [flip(r, 0) for r in rows], False)
    for case in range(6):
        z = balanced(b, rng)
        table = bits(rng.randrange(1 << p), p)
        base = history(z, table)
        changes = [history(z, flip(table, i)) for i in range(p)]
        batch("table", [base]+changes, True)
        direct = [table[v*b+u] for u in range(b) for v in range(b)]
        for i in range(p):
            assert base[start+i] == sum(direct[i+1:] if i < p//2 else direct[:i+1]) % 2
        for g in range(b):
            probes = changes[g*b:g*b+b]
            assert all(any(a[j] != base[j] for a in probes)
                       for j in range(start, len(base)-p))
        counts["dense"] += len(perm)
        if case == 0:
            for offset in range(0, len(perm), 128):
                batch("corrupt", [flip(base, start+j)
                                  for j in range(offset, min(offset+128, len(perm)))], False)
        wrong = [flip(base, len(base)-p+j) for j in range(p)]
        batch("false", wrong, False)
        batch("split_false", [wrong[0]], True, split)
        batch("split_true", [base], False, split)
        for bit in sorted({0, b.bit_length()-2}):
            new, stale = [], []
            for i in range(p):
                other = list(z)
                other[i] ^= 1 << bit
                new.append(history(other, table))
                stale.append(flip(base, i*(p.bit_length()-1)+bit))
            batch("new_name", new, True)
            batch("old_history", stale, False)
            batch("wrong_new", [flip(a, len(a)-p+i) for i, a in enumerate(new)], False)
        alternative = [name ^ 1 for name in z]
        left, right = [history(names, [1]*p) for names in (z, alternative)]
        assert left[-p:] == right[-p:] and left[start:-p] != right[start:-p]
        batch("all_one_splice", [left[:start]+right[start:], right[:start]+left[start:]], False)
    print(route.__name__, p, len(perm), cost, splitcost, dict(counts))


if __name__ == "__main__":
    for s in (bitonic, odd_even):
        for n in (4, 16):
            test(s, n)
