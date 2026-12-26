"""Expand the unary escape after deleting dedicated pair gates. Standard library."""

import sys
from collections import Counter
from itertools import combinations, product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ge-unary-density"))
from density import incidences
from rounding import clean, expand, EMPTY
from shares import cube, gate, multiply, scaled, value


def verify(delay, tail, m, pads):
    rows = incidences(delay, tail)
    stages = delay + tail
    sources = set()
    errors = {}
    carry = {}
    node = len(rows)

    def tree(ids, name):
        nonlocal node
        root = ids[0]
        errors[name] = []
        for leaf in ids[1:]:
            allowed, addition, both = gate(root, leaf, node, m)
            sources.update(allowed)
            errors[name].extend(addition)
            if len(ids) == 2:
                carry[name] = both
            root = node
            node += 1
        unit = list(value(root, m, int(name != "*"), padded=True))
        sources.update(u for u, _ in unit)
        return unit + scaled(errors[name], -1 if name == "*" else 1)

    # All indices and the global tree, no gates on arbitrary pairs.
    proof = tree(list(range(len(rows))), "*")
    blocks = {j: tree([i for i, row in enumerate(rows) if j in row], j)
              for j in sorted(set().union(*rows))}
    proof.extend(blocks["u"])
    for k in range(stages):
        proof.extend(blocks[f"c{k}"])
        if k >= delay:
            third = 4 + 3*k
            name = f"b{k}"
            assert [i for i, row in enumerate(rows) if name in row] == [third-1, third]
            proof.extend(multiply(value(third, m), blocks[name]))
            proof.extend(scaled(carry[name], -1))

    # Give each raw source its own extra bits, identifying one source per term.
    # Choose deterministic integer identifiers for the fresh variables.
    ordered = sorted(sources, key=lambda s: sorted(map(repr, s)))
    ids = {u: i for i, u in enumerate(ordered)}
    terms = clean(proof)
    assert expand(terms.items()) == {EMPTY: 1}
    assert all(len(s) == m+2 for s in sources)
    assert max(map(len, terms)) == 2*m+2
    padded = Counter()
    for u, c in terms.items():
        chosen = next(s for s in map(frozenset, combinations(u, m+2)) if s in ids)
        names = [("pad", ids[chosen], j) for j in range(pads)]
        for bits in product((0, 1), repeat=pads):
            extra = cube(names, bits)
            assert len(chosen | extra) == m+2+pads
            padded[u | extra] += c
    assert expand(padded.items()) == {EMPTY: 1}
    assert max(map(len, padded)) == (m+2+pads)+m
    print("delay, tail, m, pads, raw sources, merged mass, escape width",
          delay, tail, m, pads, len(sources), sum(map(abs, padded.values())),
          max(map(len, padded)))


if __name__ == "__main__":
    verify(1, 1, 1, 2)
    verify(2, 3, 2, 1)
    verify(1, 2, 3, 1)
