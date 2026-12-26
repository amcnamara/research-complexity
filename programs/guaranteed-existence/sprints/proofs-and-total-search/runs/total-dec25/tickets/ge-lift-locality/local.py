"""Finite tests for tables.md and ledger.md. Parameters here are smaller."""

from collections import Counter
from itertools import combinations, product
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ge-lift-allfields"))
from wires import Counts, audit, descent, graph, pyramid  # noqa: E402


def fibers():
    # Eight address pairs around a cycle. Every proper nonempty subset
    # peels. On the full cycle, no private cell and an actual dependency.
    masks = [(1 << i) | (1 << (4 + (i + z) % 4)) for i in range(4) for z in range(2)]
    tested = 0
    for t in range(1, 9):
        for cells in combinations(masks, t):
            unique = 0
            for i in range(8):
                unique += sum((x >> i) & 1 for x in cells) == 1
            outputs = Counter(
                tuple((s & x).bit_count() % 2 for x in cells) for s in range(256)
            )
            if t < 8:
                assert unique > 0
                assert len(outputs) == 1 << t and set(outputs.values()) == {
                    1 << (8 - t)
                }
                tested += 1
            else:
                assert unique == 0 and len(outputs) == 128
    return tested


# For 191 logical bits we use two base-16 digits, two 4-bit indices per
# stage, and two-bit data words. The tables belong entirely to Alice.
def example(mode, rng):
    cells = {}
    for i in range(16):
        cells[("first", i)] = i + 16 * i
        for j, z in product(range(2), range(16)):
            cells[("next", j, i, z)] = [i, z * 16][j]
    if mode == "bad":
        cells = dict.fromkeys(cells, 0)
    elif mode == "random":
        cells = {where: rng.randrange(256) for where in cells}
    for name, j, i in product("ABC", range(2), range(16)):
        cells[(name, j, i)] = rng.randrange(4)
    return cells


def read_bit(x, probe):
    a, z = divmod(x, 16)
    y = probe(("first", a), 8)
    v = probe(("next", 0, y % 16, z), 8) ^ probe(("next", 1, y // 16, z), 8)
    tables = [
        probe((name, 0, v % 16), 2) ^ probe((name, 1, v // 16), 2) for name in "ABC"
    ]
    addr, left, right = tables
    return ((~addr & left) | (addr & right)).bit_count() % 2


def evaluate(gate, cells):
    transcript = []
    fixed = {}

    def probe(key, width):
        v = cells[key]
        for i in range(width):
            b = (v >> i) & 1
            transcript.append(b)
            fixed[key, i] = b
        return v

    def value(x):
        if x < 0:
            return int(x == -1)
        return read_bit(x, probe)

    prev, e, end = map(value, gate)
    assert len(transcript) <= 108
    # Replay knows only the gate name and announced bits. It must
    # reconstruct exactly the same addresses and values.
    stream = iter(transcript)
    replay = {}

    def verify(key, width):
        val = 0
        for i in range(width):
            b = next(stream)
            assert replay.setdefault((key, i), b) == b
            val |= b << i
        return val

    assert [read_bit(x, verify) if x >= 0 else int(x == -1) for x in gate] == [
        prev,
        e,
        end,
    ]
    assert replay == fixed and next(stream, None) is None
    return end - prev - e, tuple(transcript), len(fixed)


def controls(mode):
    s = Counts(2, 2)
    dag = pyramid(2)
    n = len(s.forms)
    assert n + len(dag) == 191
    rng = Random(931)
    largest = 0
    seen = set()
    for trial in range(24):
        cells = example(mode, rng)
        decoded = [read_bit(x, lambda key, w: cells[key]) for x in range(191)]
        if mode == "bad":
            assert len(set(decoded)) == 1
        bits = decoded[:n] + [0, 1]
        valid = []
        weight = 0
        for label, (i, side, gate) in enumerate(s.gates):
            err, leaf, width = evaluate(gate, cells)
            largest = max(largest, width)
            u, e, v = gate
            assert err == bits[v] - bits[u] - bits[e]
            if err:
                seen.add((label, leaf))
            valid.append(err != 0)
            if i < s.m:
                weight += (-1) ** side * 2**i * err
        assert weight == 1
        blocks = descent(s.n, dag, decoded[n:], valid)
        graph(s, bits, valid, "parity")
        graph(s, bits, valid, "directed")
        inj = graph(s, bits, valid, "injection")
        if trial == 0:
            full = audit(1, *inj, valid, blocks)
    return largest, len(seen), full


def orders(selected):
    seq = [[(0, 0)]]
    for v, s in enumerate(selected, 1):
        middle = [(v, i) for i in range(6) if i // 2 != s]
        seq.append([(v, 2 * s), *middle, (v, 2 * s + 1)])
    assert all(len(path) == len(set(path)) for path in seq)
    return seq


def path_checks():
    # All directed edge subsets in one topological order on four nodes.
    # This includes reversed orientations up to relabeling. Check the
    # undirected version separately with ports assigned in neighbor order.
    count = [0, 0]
    for flags in product((0, 1), repeat=6):
        edges = [p for p, z in zip(combinations(range(4), 2), flags, strict=True) if z]
        adj = [
            sorted(b if a == v else a for a, b in edges if v in (a, b))
            for v in range(4)
        ]
        if len(adj[0]) != 1 or max(map(len, adj)) > 2:
            continue
        for selected in product(range(3), repeat=3):
            paths = orders(selected)
            nodes = [n for block in paths for n in block]
            inner = [(x, y) for path in paths for x, y in zip(path, path[1:])]

            def end(v, w):
                return paths[v][0 if adj[v].index(w) == 0 else -1]

            links = inner + [(end(v, w), end(w, v)) for v, w in edges]
            degrees = Counter(x for pair in links for x in pair)
            assert len(set(map(frozenset, links))) == len(links)
            assert degrees[0, 0] == 1 and max(degrees.values()) == 2
            got = {(v, i // 2) for v, i in nodes if v and degrees[v, i] != 2}
            assert got == {(v, selected[v - 1]) for v in range(1, 4) if len(adj[v]) < 2}
            count[0] += 1
            if len(dict(edges)) != len(edges) or len({b for a, b in edges}) != len(
                edges
            ):
                continue
            directed = inner + [(paths[v][-1], paths[w][0]) for v, w in edges]
            pre = {b: a for a, b in directed}
            suc = dict(directed)
            assert len(pre) == len(suc) == len(directed)
            assert (0, 0) not in pre and (0, 0) in suc
            level = {
                (v, i): 7 * (4 - v) + 6 - j
                for v, path in enumerate(paths)
                for j, (_, i) in enumerate(path)
            }
            assert all(level[x] > level[y] for x, y in directed)
            assert {((v, i // 2)) for v, i in nodes if (v, i) not in suc} == {
                (v, selected[v - 1]) for v in range(1, 4) if v not in dict(edges)
            }
            assert {(v, i // 2) for v, i in nodes if v and (v, i) not in pre} == {
                (v, selected[v - 1])
                for v in range(1, 4)
                if all(b != v for a, b in edges)
            }
            count[1] += 1
    return count


if __name__ == "__main__":
    print("proper nonempty subsets with equal fibers", fibers())
    print("undirected and decreasing path tests", *path_checks())
    for mode in ("good", "random", "bad"):
        print(
            "routing, max gate support, distinct failing leaves, SoML audit",
            mode,
            *controls(mode),
        )
