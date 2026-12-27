"""Recover signed names with no row masks. All nonpivot payload bits are zero."""

from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random
import sys

from controls import full

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sb-correction"))
from check import bits, decision, legal


def observe(n, pivot, cols, accept):
    """Only the pivot and a few signed column pairs are named. A response
    is a bit mask marking the experiments which kept this acceptance."""
    pairs = []
    stats = Counter()
    public = {pivot} | {p for pair in cols for p in pair}
    choices = [p for p in range(n) if p not in public]
    for i, j in combinations(choices, 2):
        two = (1 << i) | (1 << j)
        for z, (p, q) in enumerate(cols):
            four = two | (1 << p) | (1 << q)
            for b, word in enumerate((four, four | (1 << pivot))):
                code = accept(word)
                if code:
                    pairs.append((code, (i, j), z, b))
    stats["probes"] = len(choices)*(len(choices)-1)*len(cols)
    return pairs, stats


def partial(experiment, a, observations):
    rows = {}
    for code, pair, z, b in observations:
        if code >> experiment & 1:
            line = rows.setdefault(pair, [None]*(a+2))
            assert line[z] is None
            line[z] = b
    seen = sorted(rows)
    matrix = [rows[p] for p in seen]
    matrix.extend([[None]*(a+2) for _ in range(2*(1 << a)-len(matrix))])
    return seen, matrix


def recover(a, matrix, extra):
    name_to_bit = {}
    stream = iter(extra)
    for row in matrix:
        values = [next(stream) if b is None else b for b in row]
        alpha = values[a]
        x = sum((b ^ alpha) << (a-1-j) for j, b in enumerate(values[:a]))
        assert (x, alpha) not in name_to_bit
        name_to_bit[x, alpha] = values[-1] ^ alpha
    assert next(stream, None) is None
    m = 1 << a
    assert all(name_to_bit[x, 0] == name_to_bit[x, 1] for x in range(m))
    return sum(name_to_bit[x, 0] << x for x in range(m))


def run(order, table, rng):
    a, m, n = 7, 128, len(order)
    legal(table, a)
    y = 2*(m+len(table))
    pivot = order[y]

    def pair(i):
        return tuple(sorted((order[i], order[n-1-i])))

    pairs = {pair(i): i for i in range(2*m)}
    cols = [pair(2*m+2*z) for z in range(a+2)]
    # Oracle on the probe domain. Each legal word must have exactly one
    # matched row pair among the two positions left unspecified. Generate
    # every possible acceptance and check it against the original decision.
    responses = {}
    lines = {}
    for p, i in pairs.items():
        bits_seen = []
        for z in range(a+2):
            bit = bits(table[z], i//2) ^ (i & 1)
            bits_seen.append(bit)
            support = p+cols[z]
            four = sum(1 << t for t in support)
            for b in (0, 1):
                occupied = set(support)
                if b:
                    occupied.add(pivot)
                logical = bytes(int(t in occupied) for t in order)
                assert decision(table, a, logical) == (b == bit)
            keep = [True, False, i % 7 != 0, z != a, z >= a,
                    rng.randrange(8) != 0, i % 3 == 0 and z == 0]
            word = four | (bit << pivot)
            assert word not in responses
            responses[word] = sum(int(v) << j for j, v in enumerate(keep))
        lines[p] = bits_seen

    found, stats = observe(n, pivot, cols, lambda word: responses.get(word, 0))
    assert len(found) == 2*m*(a+2)
    for experiment in range(7):
        visible, matrix = partial(experiment, a, found)
        hidden = sorted(set(lines)-set(visible), reverse=True)
        extra = []
        for row, p in zip(matrix, visible+hidden, strict=True):
            for b, bit in zip(row, lines[p], strict=True):
                if b is None:
                    extra.append(bit)
                else:
                    assert b == bit
        assert len(extra) == sum(1 - (v >> experiment & 1) for v in responses.values())
        assert recover(a, matrix, extra) == table[a+1]
        stats["experiments"] += 1
        stats["holes"] += len(extra)
        stats["absent pairs"] += len(hidden)
    return stats


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rng = Random(333)
    n = 5*128+4*57
    total = Counter()
    for z, order in enumerate((list(range(n)), list(reversed(range(n))),
                               rng.sample(range(n), n), rng.sample(range(n), n))):
        table = full(7, tuple((z*x+z//3) % 3 for x in range(8)))
        total.update(run(order, table, rng))
    print(dict(total))
