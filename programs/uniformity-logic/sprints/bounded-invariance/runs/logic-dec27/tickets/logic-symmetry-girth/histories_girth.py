"""Read the degree ticket's two-tape fixtures through the girth decoder."""
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import sys

from arms import all_starts, fixture, make

# Check imports from the degree ticket, revision 65c92b2356fd6c203e4bb7815879cd642ee42c06.
sys.dont_write_bytecode = True
source = Path(__file__).resolve().parents[1] / "logic-symmetry-degree"
for name, digest in [
    ("histories", "0101548d6cf8c87897bacf53d8655075fc0edf848a66badc81b7bf948ed157a9"),
    ("integration", "a831af94888eb708508c0584886ffd778baad4046355c6133147ce682696f310"),
    ("squares", "5eba8ed90e0be63fccb9d8522f54795f8583b6a3dd794748b687a12993808b2c"),
    ("ports", "16e28bd0933705a6cadd44345012c3dc31d2a22a68a6797e33790836f56be456"),
]:
    assert sha256((source / (name+".py")).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(source))
from integration import fixture as tape_fixture, labels, positions, rule


def cases(n):
    good = labels(n)
    h, v = positions(n)
    yield good, h, v, True
    wrong = good.copy()
    wrong[0] = replace(good[0], data=(0, 1, 0, 1, 1))
    yield wrong, h, v, False
    yield [replace(x, x=False, y=False, sign=1) for x in good], h, v, False
    if n > 1:
        for field in ("x", "y"):
            yield [replace(x, **{field: False}) for x in good], h, v, False
        rows = good.copy()
        d, p, s, a, b = rows[0].digit
        rows[0] = replace(rows[0], digit=(d, p, s, a, (b+2) % 4-1))
        yield rows, h, v, False
        up = v.copy()
        up[0], up[1] = up[1], up[0]
        yield good, h, up, False
        # A single connected layout with two histories joined at their seams.
        # Swapping destinations across every row keeps commutation.
        m = n*n
        joined = h+[i+m for i in h]
        vv = v+[i+m for i in v]
        for i in range(n-1, m, n):
            joined[i], joined[i+m] = joined[i+m], joined[i]
        yield good*2, joined, vv, True
        yield good+wrong, joined, vv, False


def replay(n, girth):
    data = list(cases(n))
    alphabet = list(dict.fromkeys(x for rows, *_ in data for x in rows))
    verify = rule(tape_fixture(n-1)[1])
    sample = fixture(girth, len(alphabet))
    p = sample[0]

    def check(*indices):
        verify(*(alphabet[i] for i in indices))

    total = 0
    for i, (rows, h, v, ok) in enumerate(data):
        g, cells = make(sample, [alphabet.index(x) for x in rows], h, v, seed=629+i)
        hits = all_starts(g, p, check)
        expected = {u: cell.x for cell in cells for u in cell.votes}
        assert hits.items() <= expected.items()
        assert len(g) == p.C*len(rows)
        assert (2*len(hits) == len(g)) == ok
        if ok:
            assert hits == expected
        total += len(g)
        print("case", i, "vertices", len(g), "true", len(hits))
    print("side", n, "girth", girth, "labels", p.q, "graphs", len(data), "starts", total)


if __name__ == "__main__":
    replay(1, 5)
    replay(2, 4)
