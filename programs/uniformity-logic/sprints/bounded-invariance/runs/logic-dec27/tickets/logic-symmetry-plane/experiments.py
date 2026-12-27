"""Checks on connected histories, defective joins, and the planarity guard."""
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import sys

from cubes import bp, cost, edge
from drawing import clipped, euler, make
from reader import evaluate

# Two-tape and carry fixtures at 65c92b2356fd6c203e4bb7815879cd642ee42c06.
src = Path(__file__).resolve().parents[1]/"logic-symmetry-degree"
for name, digest in [
    ("histories", "0101548d6cf8c87897bacf53d8655075fc0edf848a66badc81b7bf948ed157a9"),
    ("integration", "a831af94888eb708508c0584886ffd778baad4046355c6133147ce682696f310"),
    ("squares", "5eba8ed90e0be63fccb9d8522f54795f8583b6a3dd794748b687a12993808b2c"),
    ("ports", "16e28bd0933705a6cadd44345012c3dc31d2a22a68a6797e33790836f56be456"),
]:
    assert sha256((src/(name+".py")).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(src))
from integration import labels, rule, fixture


def connected(g):
    seen = {0}
    todo = [0]
    while todo:
        for u in g[todo.pop()]-seen:
            seen.add(u)
            todo.append(u)
    return len(seen) == len(g)


def check_run(w, h, row, alphabet, check, ok):
    q = len(alphabet)
    g, _, plans = make(w, h, q, [alphabet.index(x) for x in row], seed=612+w*h)
    hits = evaluate(g, q, alphabet, check)
    target = {f: c.x for c in plans for f in c.votes}
    assert hits.items() <= target.items() and (hits == target) == ok
    assert len(g) == w*h*cost(q)
    assert (len(g) == 2*len(hits)) == ok
    print("history", w, h, "size", len(g), "true", len(hits))
    return g, target


def histories():
    # As in CLOCK's replay, index the transitions by side but identify
    # the initial states. Some branches may stop immediately.
    words, table = {}, {}
    for n in (1, 2, 3):
        bits = clipped(n, n)[0]
        words[n] = [replace(z, x=a, y=b, data=((n, z.data[0]), *z.data[1:]))
                    for z, (a, b) in zip(labels(n), bits)]
        for t, (x, y, inst) in fixture(n-1)[1].items():
            table[n, t] = (0 if x == 0 else (n, x)), (None if y is None else (n, y)), inst
    check = rule(table)
    alphabet = list(dict.fromkeys(z for row in words.values() for z in row))
    print("common alphabet", len(alphabet))
    samples = {n: check_run(n, n, words[n], alphabet, check, True) for n in words}
    joined, plan = [], {}
    for n in (2, 2, 1):
        g, hits = samples[n]
        k = len(joined)
        joined.extend({x+k for x in row} for row in g)
        plan.update({x+k: y+k for x, y in hits.items()})
    assert len(joined) == len(samples[3][0]) and not connected(joined)
    assert evaluate(joined, len(alphabet), alphabet, check) == plan
    print("same order disconnected", len(joined))
    # Connect the two copies across the seam via transpositions in a 4x2 rectangle.
    wide = [words[2][2*y+x % 2] for y in range(2) for x in range(4)]
    check_run(4, 2, wide, alphabet, check, False)
    z = words[2][0]
    d, a, b, l, r = z.digit
    for bad in [replace(z, x=1-z.x), replace(z, data=(z.data[0], 1, 0, 1, 1)),
                replace(z, digit=(d, a, b, l, (r+2) % 4-1))]:
        check_run(2, 2, [bad]+words[2][1:], alphabet+[bad], check, False)


def switch(g, a, b, x, y):
    for u, v in ((a, b), (x, y)):
        g[u].remove(v)
        g[v].remove(u)
    edge(g, a, x)
    edge(g, b, y)
    assert bp.cubic(g) and bp.parts(g) is not None and connected(g)


def controls():
    g, rot, (c,) = make(1, 1, 1, [0])
    # Join P0 to the incoming P1 and reciprocally. The witness is still
    # planar after reversing one of the two hub rotations.
    switch(g, c.tips[2], c.tips[4], c.tips[5], c.tips[3])
    rot[c.y].reverse()
    for s, z in ((2, 5), (5, 2), (3, 4), (4, 3)):
        tip = c.tips[s]
        rot[tip][1] = c.tips[z]
    euler(g, rot)
    assert not evaluate(g, 1)

    # Reverse a full long detour and then corrupt two different short ones.
    g, _, (c,) = make(1, 1, 1, [0])
    p, r, (a, b) = c.units[1, 1]
    switch(g, p, a[0], b[1], r)
    hits = evaluate(g, 1)
    assert set(hits) == (c.votes-set(a)) | set(b)
    p, r, (a,) = c.units[1, 2]
    s, _, (b,) = c.units[1, 3]
    switch(g, p, a[0], b[0], s)
    assert not evaluate(g, 1)

    # Flip just the perfect matching of A with B. Then disrupt c and v.
    g, _, (c,) = make(1, 1, 1, [0])
    p, _, (a,) = c.units[1, 2]
    switch(g, a[2], a[3], a[5], a[4])
    assert set(evaluate(g, 1)) == c.votes
    _, _, (b,) = c.units[1, 3]
    switch(g, a[6], a[7], b[7], b[6])
    assert not evaluate(g, 1)
    print("planar crossed types, reversed unit, misplaced roots, matching, split opposite pair")

    # Three cells, two opposite 3-cycles. Contract arms to get K3,3.
    g, _, plans = make(3, 1, 1, [0]*3)
    pair = clipped(3, 1)[1]
    for j in range(2):
        for i, d in enumerate(pair[j]):
            x, y = plans[i].tips[2+j], plans[d].tips[4+j]
            g[x].remove(y)
            g[y].remove(x)
        for i in range(3):
            edge(g, plans[i].tips[2+j], plans[(i+1+j) % 3].tips[4+j])
    assert connected(g) and bp.cubic(g) and bp.parts(g) is not None
    assert evaluate(g, 1) == {u: c.x for c in plans for u in c.votes}
    print("nonplanar before guard", len(g), "true", len(g)//2)


if __name__ == "__main__":
    controls()
    histories()
