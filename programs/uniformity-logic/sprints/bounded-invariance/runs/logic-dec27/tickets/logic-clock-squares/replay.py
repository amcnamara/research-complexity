"""Finite adverse tests on shuffled graphs. Run with python3 -B replay.py."""
from collections import Counter
from dataclasses import replace
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from random import Random
import sys

from pointed import voters

# Pinned generation and local fixtures at 65c92b2356fd6c203e4bb7815879cd642ee42c06.
source = Path(__file__).resolve().parent.parent / "logic-symmetry-degree"
for file, digest in {
    "ports": "16e28bd0933705a6cadd44345012c3dc31d2a22a68a6797e33790836f56be456",
    "histories": "0101548d6cf8c87897bacf53d8655075fc0edf848a66badc81b7bf948ed157a9",
    "integration": "a831af94888eb708508c0584886ffd778baad4046355c6133147ce682696f310",
    "squares": "5eba8ed90e0be63fccb9d8522f54795f8583b6a3dd794748b687a12993808b2c",
}.items():
    assert sha256((source / (file+".py")).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(source))
from integration import fixture, labels, positions, rule
from ports import make, size, reader


def union(gs):
    out = []
    for g in gs:
        n = len(out)
        out.extend({n + x for x in row} for row in g)
    return out


def graph(xs, h, v, alphabet, mode, isolates, seed):
    """Remove a last tail position per corner in mode one, then relabel."""
    g, blocks = make([alphabet.index(x) for x in xs], h, v, 10+len(alphabet), seed)
    delete, true = set(), set()
    for (_, tail, _), letter in zip(blocks, xs):
        if letter.x and letter.y:
            true.update(tail[:-1])
            if mode == 1:
                delete.add(tail[-1])
        else:
            true.update(tail)
    n = len(g)
    g.extend(set() for _ in range(isolates))
    if isolates == mode:
        true.update(range(n, len(g)))
    order = [x for x in range(len(g)) if x not in delete]
    Random(seed+37).shuffle(order)
    code = {x: j for j, x in enumerate(order)}
    ans = [{code[y] for y in g[x] - delete} for x in order]
    assert all(len(row) <= 3 and x not in row and all(x in ans[y] for y in row)
               for x, row in enumerate(ans))
    return ans, {code[x] for x in true}


def catalogue(sides):
    # Remap tags and states so a single machine can stop initially
    # or use one of several disjoint chains from the same initial state.
    table, letters = {}, {}
    for w in sides:
        def state(s):
            return 0 if s == 0 else (w, s)
        for t, (a, b, instr) in fixture(w-1)[1].items():
            table[w, t] = state(a), None if b is None else state(b), instr
        letters[w] = [replace(x, data=((w, x.data[0]), *x.data[1:])) for x in labels(w)]
    return letters, rule(table)


stats = Counter()


def inspect(g, alphabet, check, mode, balanced, true=None):
    v = voters(g, alphabet, check, mode)
    assert (2 * len(v) == len(g)) == balanced
    if true is not None:
        assert v == true, (len(v), len(true))
    stats["graphs"] += 1
    stats["starts"] += len(g)
    stats["balanced"] += balanced
    return 2 * len(v) - len(g)


def same_machine():
    letters, check = catalogue((1, 2, 3))
    alphabet = list(dict.fromkeys(x for xs in letters.values() for x in xs))
    c = size(10+len(alphabet))
    for mode in (1, 2):
        good = {}
        for w, xs in letters.items():
            g, expected = graph(xs, *positions(w), alphabet, mode, mode, 20+w)
            assert len(g) == 2*c*w*w + 2*(mode-1)
            inspect(g, alphabet, check, mode, True, expected)
            good[w], _ = graph(xs, *positions(w), alphabet, mode, 0, w)
            if w == 1:
                inspect(union([g, g]), alphabet, check, mode, False)
        iso = [set() for _ in range(mode)]
        edge = [{1}, {0}]
        for parts in ((1, 2, 2), (1, 1, 1)):
            # For one isolate restore the two missing vertices as an edge.
            fake = union([good[i] for i in parts] + [edge if mode == 1 else [], iso])
            area = sum(w*w for w in parts)
            assert len(fake) == 2*c*area + 2*(mode-1)
            assert inspect(fake, alphabet, check, mode, False) == -4
            print("mode, area, size, rejected excess", mode, area, len(fake), -4, flush=True)
    print("common table, letters and cell half", len(alphabet), c, flush=True)


def mixtures():
    # This alphabet contains every fixture letter and every tested mutation.
    w = 2
    xs = labels(w)
    check = rule(fixture(w-1)[1])
    h, v = positions(w)
    faults = []
    for x, y in ((True, False), (False, True), (False, False)):
        faults.append([replace(u, x=x and u.x, y=y and u.y, sign=u.sign if x or y else 1)
                       for u in xs])
    faults.append([replace(xs[0], data=(0, 1, 0, 1, 1))] + xs[1:])
    faults.append([replace(xs[0], digit=(*xs[0].digit[:-1], 2))] + xs[1:])
    alphabet = list(dict.fromkeys(x for row in [xs, *faults] for x in row))
    for mode in (1, 2):
        for j in range(5):
            g, expected = graph(xs, h, v, alphabet, mode, j, j+15)
            inspect(g, alphabet, check, mode, j == mode, expected if j else set())
        for join in (False, True):
            hh, vv = h+[a+4 for a in h], v+[a+4 for a in v]
            if join:
                for r in (1, 3):
                    hh[r], hh[r+4] = hh[r+4], hh[r]
            assert all(hh[vv[i]] == vv[hh[i]] for i in range(8))
            g, expected = graph(xs*2, hh, vv, alphabet, mode, mode, 51)
            assert inspect(g, alphabet, check, mode, False, expected) == -mode
        for j, broken in enumerate(faults):
            hh, vv = h+[i+4 for i in h], v+[i+4 for i in v]
            g, _ = graph(xs+broken, hh, vv, alphabet, mode, mode, 77+j)
            inspect(g, alphabet, check, mode, False)
        g, _ = graph(xs, h, v, alphabet, mode, mode, 71)
        inspect(union([g, [{1, 2}, {0, 2}, {0, 1}]]), alphabet, check, mode, False)
        inspect(union([g, [{1}, {0}]]), alphabet, check, mode, False)
    print("mixtures and seams checked", flush=True)


def controls():
    xs = labels(1)
    check = rule(fixture(0)[1])
    k = 11
    # The old sentence balances a disjoint double.
    old, _ = make([0], [0], [0], k)
    twice = union([old, old])
    for g in (old, twice):
        read, _ = reader(g, k, lambda *cs: check(*(xs[i] for i in cs)))
        assert 2*sum(read(f) is not None for f in range(len(g))) == len(g)
    tiny = [{1}, {0}, set(), set()]
    assert voters(tiny, xs, check, 2, guard=False) == {2, 3}
    inspect(tiny, xs, check, 2, False, set())
    for mode in (1, 2):
        g, expected = graph(xs, [0], [0], xs, mode, mode, 111)
        inspect(g, xs, check, mode, True, expected)
        for a, b in combinations(range(len(g)), 2):
            deletion = b in g[a]
            if not deletion and (max(len(g[a]), len(g[b])) >= 3 or (13*a+b) % 251):
                continue
            g[a] ^= {b}
            g[b] ^= {a}
            inspect(g, xs, check, mode, False)
            stats["deletions" if deletion else "sampled insertions"] += 1
            g[a] ^= {b}
            g[b] ^= {a}
    print("unmodified disjoint double balanced, unguarded four-point failure reproduced",
          flush=True)


if __name__ == "__main__":
    same_machine()
    mixtures()
    controls()
    print(dict(stats))
