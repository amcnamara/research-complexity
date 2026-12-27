"""Use the exact history checks from the published degree comparison
on cubic graphs, with alphabets restricted to the tested fixtures.
"""
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import sys
from cubic import all_starts, cost, make

# logic-symmetry-degree at 65c92b2356fd6c203e4bb7815879cd642ee42c06
sys.dont_write_bytecode = True
source = Path(__file__).resolve().parents[1] / "logic-symmetry-degree"
for name, digest in [
    ("histories", "0101548d6cf8c87897bacf53d8655075fc0edf848a66badc81b7bf948ed157a9"),
    ("integration", "a831af94888eb708508c0584886ffd778baad4046355c6133147ce682696f310"),
    ("squares", "5eba8ed90e0be63fccb9d8522f54795f8583b6a3dd794748b687a12993808b2c"),
    ("ports", "16e28bd0933705a6cadd44345012c3dc31d2a22a68a6797e33790836f56be456")
]:
    assert sha256((source / (name+".py")).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(source))
from integration import labels, rule, positions, fixture


def run(n):
    good = labels(n)
    h, v = positions(n)
    m = n*n
    bad = good.copy()
    bad[0] = replace(good[0], data=(0, 1, 0, 1, 1))
    blind = [replace(c, x=False, y=False, sign=1) for c in good]
    cases = [(good, h, v, True), (bad, h, v, False), (blind, h, v, False)]
    if n == 2:
        hh = h+[j+m for j in h]
        vv = v+[j+m for j in v]
        cases.extend([(good*2, hh, vv, True), (good+bad, hh, vv, False)])
        joined = hh.copy()
        for i in range(n-1, m, n):
            joined[i], joined[i+m] = joined[i+m], joined[i]
        cases.append((good*2, joined, vv, True))
        broken = v.copy()
        broken[0], broken[1] = broken[1], broken[0]
        cases.append((good, h, broken, False))
        carry = good.copy()
        d, p, z, a, b = good[0].digit
        carry[0] = replace(good[0], digit=(d, p, z, a, (b+2) % 4-1))
        cases.append((carry, h, v, False))
    alphabet = list(dict.fromkeys(c for rows, *_ in cases for c in rows))
    q = len(alphabet)
    verify = rule(fixture(n-1)[1])
    total = 0
    for i, (values, right, up, accept) in enumerate(cases):
        g, cells = make([alphabet.index(c) for c in values], right, up, q, seed=44+i)
        hits = all_starts(g, q, lambda *tags: verify(*(alphabet[j] for j in tags)))
        planned = {u: c.root for c in cells for u in c.votes}
        assert len(g) == cost(q)*len(values)
        assert (2*len(hits) == len(g)) == accept
        assert hits.items() <= planned.items()
        if accept:
            assert hits == planned
        total += len(g)
    print("side", n, "alphabet", q, "graphs", len(cases), "starts", total)


if __name__ == "__main__":
    for n in (1, 2, 3):
        run(n)
