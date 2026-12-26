"""Check rank descent with repeated, overlapping, and dependent rows."""
from collections import Counter
from itertools import product
from random import Random

counts = Counter()


def span(rows):
    out = {0}
    for i in rows:
        out |= {x ^ i for x in out}
    return out


def basis(rows, fixed):
    out = []
    space = span(fixed)
    for row in rows:
        if row not in space:
            out.append(row)
            space |= {x ^ row for x in space}
    return tuple(out)


def answers(x, rows):
    return tuple((x & row).bit_count() & 1 for row in rows)


def check(inputs, clauses, fixed, width, stop):
    assert inputs and len(span(fixed)) == 2 ** len(fixed)
    unresolved = []
    for rows, table in clauses:
        residual = basis(rows, fixed)
        assert len(residual) <= width
        reduced = {}
        for x in inputs:
            point = answers(x, residual)
            y = table[answers(x, rows)]
            assert reduced.setdefault(point, y) == y
        assert len(reduced) == 2 ** len(residual)
        if not any(reduced.values()):
            counts["false leaves"] += 1
            return set()
        if not all(reduced.values()):
            unresolved.append((residual, reduced))
    if not unresolved:
        counts["true leaves"] += 1
        return inputs
    selected = []
    bad = []
    for rows, table in unresolved:
        if len(basis(rows, fixed + tuple(selected))) == len(rows):
            selected.extend(rows)
            bad.append((rows, next(p for p in table if not table[p])))
            if len(bad) >= stop:
                assert len(span(selected)) == 2 ** len(selected)
                exact = evaluate(inputs, clauses)
                assert all(answers(x, r) != y for r, y in bad for x in exact)
                counts["pattern leaves"] += 1
                return exact
    assert selected
    counts["internal"] += 1
    partition = {}
    for x in inputs:
        partition.setdefault(answers(x, selected), set()).add(x)
    assert len(partition) == 2 ** len(selected)
    found = set()
    for cell in partition.values():
        found |= check(cell, unresolved, fixed + tuple(selected), width - 1, stop)
    return found


def evaluate(inputs, clauses):
    return {x for x in inputs if all(table[answers(x, rows)] for rows, table in clauses)}


def main():
    rng = Random(7642)
    n = 7
    inputs = set(range(1 << n))
    for i in range(320):
        w = 1 + i % 4
        clauses = []
        for _ in range(1 + rng.randrange(8)):
            rows = tuple(rng.randrange(1 << n) for _ in range(1 + rng.randrange(w)))
            table = {p: rng.randrange(4) > 0 for p in product(range(2), repeat=len(rows))}
            clauses.append((rows, table))
        exact = evaluate(inputs, clauses)
        for stop in (2, 3, 8):
            assert check(inputs, clauses, (), w, stop) == exact
            counts["words"] += len(inputs)
    assert len(counts) == 5 and min(counts.values()) > 0
    print(dict(counts))


if __name__ == "__main__":
    main()
