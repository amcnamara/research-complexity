"""Build both positive replacements and re-evaluate the entire proof DAG."""
from collections import Counter
from itertools import product
from pathlib import Path
from random import Random
import sys

from basis import features, select, vector

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sn-exterior"))
from exterior import closure, compile_proofs, forced, repeated, supports
from templates import candidate


def build(instance, use_columns):
    c, root, keep, left, right, join, cols = instance
    records = []
    terms = features(c.n, 2)

    def patch(out, gate, exterior, l, r, missing):
        assert gate == join and missing and l.columns and r.columns
        start = len(out.gates)
        v = {s: vector(terms, s) for s in r.rows}
        good = {(p, q) for p, q in product(l.rows, r.rows) if keep(exterior | p | q)}
        assert all((q & ~p).bit_count() <= 2 for p, q in good)
        covered = set()
        parts, sizes = [], []
        for i in l.c:
            family = [q for q in r.rows if all((p, q) in good for p in l.cols[i])]
            covered.update(product(l.cols[i], family))
            chosen = select(sorted(family, reverse=True), v)
            assert len(chosen) <= len(terms)
            sizes.append((len(family), len(chosen)))
            tests = []
            for q in chosen:
                if use_columns:
                    factors = [r.bits[j] for j in r.c if q in r.cols[j]]
                    assert factors
                else:
                    factors = [u + 2 for u in range(c.n) if q >> u & 1]
                tests.append(out.fold("&", factors))
            parts.append(out.add("&", l.bits[i], out.fold("|", tests)))
        assert covered == good
        m = out.fold("|", parts)
        cost = len(out.gates) - start
        a = len(r.c) if use_columns else c.n
        assert cost <= len(l.c) * (a * len(terms) + 2)
        records.append((m, exterior, sizes, cost))
        return m

    out, top, _, width = compile_proofs(c, root, keep, cols, repair=patch)
    (m, exterior, sizes, cost), = records
    assert len(out.gates) <= len(c.gates) * (width**2 + width**3) + cost
    return out, m, top, exterior, sizes, width, cost


def planes(n):
    """All inputs in order, least significant word first."""
    ones = (1 << (1 << n)) - 1
    return [ones // ((1 << (1 << i)) + 1) << (1 << i) for i in range(n)], ones


def unpack(bits, n):
    octets = bits.to_bytes(1 << (n-3), "little")
    return bytearray((b >> j) & 1 for b in octets for j in range(8))


def check(instance):
    src, root, keep, _, _, join, _ = instance
    p, _ = supports(src, root)
    inputs, ones = planes(src.n)
    # Ascend from all accepted supports independently of any table choices.
    target = closure(src.n, (s for s in p[root] if keep(s)))
    prod = unpack(src.evaluate(inputs, ones)[root], src.n)
    # Complete each test high branch D by the private low branch G AND target.
    assert all(target[x] == (prod[x] if keep(x) else target[x])
               for x in range(1 << src.n))
    for use_columns in [False, True]:
        out, m, top, t, sizes, width, cost = build(instance, use_columns)
        expected = closure(src.n, (s for s in p[join] if keep(t | s)))
        answers = out.evaluate(inputs, ones)
        assert unpack(answers[m], src.n) == expected
        assert unpack(answers[top], src.n) == target
    return width, sizes


def replay():
    for name, instance in [("essential", forced("essential")),
                           ("redundant", forced("redundant")), ("repeated", repeated())]:
        print(name, "width and lists", check(instance), "words", 1 << instance[0].n)
    rng, kept = Random(261226), Counter()
    for style in ("apart", "same", "nested"):
        for index in range(300):
            instance = candidate(rng, style, index)
            if instance is not None:
                check(instance)
                kept[style] += 1
        assert kept[style] > 0
    print("one-miss cases", dict(kept), "words", sum(kept.values()) * 256)


if __name__ == "__main__":
    replay()
