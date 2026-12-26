"""Exercises of actual split words, simultaneous signs, and regular copies."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm
from pathlib import Path
import sys

base = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(base/"ge-unary-three"), str(base/"ge-unary-real")]
from split import Pool, bits, complete, evaluate, lift, split
from four import Regular
from joint import injection_check


def conditional(x, blocks):
    """One common assignment to the lifted positions. Direction coins are private."""
    for salt in bits(len(x)):
        y = [0]
        for value, first in zip(x, salt):
            y.extend([first, first ^ value])
        for direction in bits(len(blocks)):
            assignment = dict(enumerate(y))
            for block, flag in zip(blocks, direction):
                assignment.update(zip(block.aux, complete(block, y, flag)))
                assert sum(evaluate(c, assignment) for c in block.sources) == evaluate(block.word, y)
            yield assignment


def single():
    # Include every possible polarity of the raw source and of the lift.
    trials = 0
    for width in range(1, 5):
        for want in bits(width):
            raw = tuple(j if b else -j for j, b in enumerate(want, 1))
            for word in lift(raw):
                block = split(word, Pool(2*width))
                for x in bits(width):
                    table = list(conditional(x, [block]))
                    for j in table[0]:
                        if j != 0:
                            count = sum(row[j] for row in table)
                            assert len(table) <= 4*count <= 3*len(table)
                    assert all(not evaluate(word, y) or x == want for y in table)
                    trials += len(table)
    print("conditional assignments, all polarities", trials)


def count_law(n):
    # Second terminal left, first right, in step order (X,L1,R1,R2).
    # Distinguish whether the right mate is earlier, equal or later.
    delta = F(1, 2**n)
    active = (n+delta)/(2*n)
    same = F(1, 2*n)
    used = (n-1)*same
    missing = delta*same
    # A fixed other left mate paired with right 1 is symmetric among the other 2n-1
    # left positions. These events do not constrain that mate's identity.
    answer = Counter({(1, 0, 1, 0): same})
    for (x, l), total in [((0, 0), 1-active), ((1, 1), used), ((1, 0), missing)]:
        answer[x, l, 0, 0] += total/(2*n-1)
        answer[x, l, 1, 1] += total*(2*n-2)/(2*n-1)
    assert sum(answer.values()) == 1 and answer[1, 0, 0, 0]+answer[1, 0, 1, 1] == missing
    return answer


def optional_law(n):
    # First left suffix, right activity and first right suffix.
    tab = Counter()
    for edges, value in injection_check(n).items():
        l = int(any(i == 0 and j > 0 for i, j in edges))
        z = int(any(j == 0 for i, j in edges))
        r = int(any(j == 0 and i > 0 for i, j in edges))
        tab[l, z, r] += value
    assert sum(tab.values()) == 1 and tab[0, 0, 0] == 0
    return tab


def pyramid_law():
    # Root and both children in the unthinned open-path law, children first.
    return {(0, 0, 0): F(-1), (0, 1, 0): F(1), (1, 0, 0): F(1)}


def local_panel(law, source, choices, selectors):
    """Coordinates requested from two overlapping words and their shared parity bits."""
    raw = [(source, 1)]
    reg = Regular(raw, len(source))
    assert Counter(reg.pushed()) == Counter(map(frozenset, reg.base))
    pool = Pool(2*len(source))
    words = list(lift(source))
    blocks = [split(words[j], pool) for j in choices]
    chosen = tuple(selectors(blocks))
    assert len(chosen) == len(set(chosen))
    indices = {x: i for i, x in enumerate(chosen)}
    sources = []
    for block in blocks:
        for c in block.sources:
            if all(abs(x) in indices for x in c):
                mask = sum(1 << indices[abs(x)] for x in c)
                want = sum(1 << indices[x] for x in c if x > 0)
                sources.append((mask, want))
    assert sources
    table = [F(0)]*(1 << len(chosen))
    for x, weight in law.items():
        if weight == 0:
            continue
        for y in conditional(x, blocks):
            i = sum(y[j] << k for k, j in enumerate(chosen))
            table[i] += weight/2**(len(x)+len(blocks))
    assert sum(table) == 1
    return table, sources


def tensor(panels):
    out, sources = [F(1)], []
    for table, tests in panels:
        sources.extend((m*len(out), v*len(out)) for m, v in tests)
        out = [a*b for b in table for a in out]
    return out, sources

def hadamard(row):
    out = list(row)
    step = 1
    while step < len(row):
        for i in range(len(out)):
            if not i & step:
                out[i], out[i+step] = out[i]+out[i+step], out[i]-out[i+step]
        step *= 2
    return out


def test(name, panel, cutoff):
    values, sources = panel
    width = len(values).bit_length()-1
    unit = lcm(*(p.denominator for p in values))
    raw = [int(p*unit) for p in values]
    full = [p*len(values) for p in raw]
    signs = hadamard(raw)
    assert hadamard(signs) == full
    keep = [p if i.bit_count() <= cutoff else 0 for i, p in enumerate(signs)]
    low = hadamard(keep)
    assert sum(low) == sum(full) == unit*len(values)
    totals = [0, 0, 0, 0, 0]

    def walk(i, mask, val, x, y):
        if i == 0:
            totals[0] += 1
            x, y = x[0], y[0]
            degree = mask.bit_count()
            if degree <= cutoff:
                assert x == y
            if any(mask & s == s and val & s == target for s, target in sources):
                totals[1] += 1
                totals[2 + (degree > cutoff)] = max(totals[2 + (degree > cutoff)], abs(y))
                if y != x:
                    totals[4] += 1
            return
        mid = 1 << (i-1)
        walk(i-1, mask | mid, val, x[:mid], y[:mid])
        walk(i-1, mask | mid, val | mid, x[mid:], y[mid:])
        walk(i-1, mask, val, [a+b for a, b in zip(x[:mid], x[mid:])],
             [a+b for a, b in zip(y[:mid], y[mid:])])

    walk(width, 0, 0, full, low)
    count, legal, small, big, changed = totals
    assert count == 3**width and legal and changed
    if name in ("optional", "pyramid"):
        assert small == 0
    print(name, "width, cutoff, masks, legal, changed, small peak, wide peak",
          width, cutoff, count, legal, changed, F(small, sum(low)), F(big, sum(low)))


if __name__ == "__main__":
    single()
    inputs = [(count_law(8), (1, -2, 3, 4)),
              (optional_law(4), (-1, -2, -3)),
              (pyramid_law(), (1, 2, -3))]
    cross = []
    for label, (table, pattern) in zip(("count", "optional", "pyramid"), inputs):
        def paired(blocks):
            size = 2 if len(blocks[0].word) == 8 else 6
            return (*range(1, size+1), *blocks[0].aux, *blocks[1].aux)

        test(label, local_panel(table, pattern, [0, 1], paired), 5)
        cross.append(local_panel(table, pattern, [0, 1],
                                 lambda bs: (1, 2, bs[0].aux[0], bs[1].aux[-1])))
    test("mixed", tensor(cross), 5)
