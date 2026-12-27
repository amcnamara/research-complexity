"""Drop the two-label restriction while retaining a genuine single miss."""
from itertools import combinations, product

from circuits import compile_proofs, planes
from checks import Positive, decide, profile, threshold


PAIRS = [1 << i | 1 << j for i, j in combinations(range(4), 2)]


def positions(t):
    return [sum(a << (4*i) for i, a in enumerate(row))
            for row in product(PAIRS, repeat=t)]


def dag(t):
    w = 4*t
    c = Positive(4*w+1)

    def side(start):
        return c.fold("&", [threshold(c, list(range(i, i+4)), 2)
                            for i in range(start, start+w, 4)])

    left, right = side(2), side(2+w)
    join = c.add("&", left, right)
    root = c.fold("|", [c.add("&", join, 2+4*w)] +
                  [c.add("&", left if i < w else right, 2+2*w+i) for i in range(2*w)])
    mask = (1 << w) - 1

    def keep(x):
        a, b, flags = x & mask, x >> w & mask, x >> (2*w)
        if flags >> (2*w) and all(((a & b) >> i & 15).bit_count() >= 2
                                  for i in range(0, w, 4)):
            return False
        for j in range(2*w):
            if flags >> j & 1:
                i, k = divmod(j, 4)
                if ((x >> (4*i) & 15) & ~(1 << k)).bit_count() >= 2:
                    return False
        return True

    counts = profile(c, root, keep)
    assert counts[left] == counts[right] == (6**t, w, 0)
    assert counts[join] == (1, 1, 1)
    assert decide(c, counts, w)[0] == 1

    def patch(out, gate, tag, l, r, missing):
        assert gate == join and tag == 1 << (4*w) and missing == 6**t * (6**t - 1)
        wires = []
        for table, offset in ((l, 0), (r, w)):
            for j in range(offset, offset+w):
                supports = {s for s in table.rows if s >> j & 1}
                key, = [key for key in table.c if table.cols[key] == supports]
                wires.append(table.bits[key])
        triples = []
        for i in range(w):
            base = i//4*4
            for j, k in combinations([z for z in range(base, base+4) if z != i], 2):
                triples.append(out.fold("&", [wires[i], wires[w+j], wires[w+k]]))
        assert len(triples) == 12*t
        result = out.fold("|", triples)
        repaired.append(result)
        return result

    repaired = []
    out, _, _, width = compile_proofs(c, root, keep, set(c.gates), repair=patch)
    assert width == w
    # Test every data word. The exterior and probe tags are not inputs to m.
    inputs, ones = planes(2*w)
    answers = out.evaluate(inputs + [0]*(2*w+1), ones)
    target = 0
    for x in range(1 << (2*w)):
        possible = [[a for a in PAIRS if not a & ~(x >> i)]
                    for i in range(0, 2*w, 4)]
        if all(possible) and any(len(set(u+v)) > 1
                                 for u, v in zip(possible[:t], possible[t:])):
            target |= 1 << x
    assert answers[repaired[0]] == target
    print("blocks", t, "width", width, "data words", ones.bit_length())


def counts(t):
    rows = positions(t)
    # For the whole list of memberships on a side, no distinct pair of rows
    # is comparable. This is also true of the raw supports on that side.
    assert len(set(rows)) == 6**t and all(q.bit_count() == 2*t for q in rows)
    incidences = 0
    for i in range(4*t):
        base = i//4*4
        family = [q for q in rows if not q >> i & 1]
        assert len(family) == 3 * 6**(t-1)
        for q in family:
            group = q & (15 << base)
            p = (q ^ (group & -group)) | (1 << i)
            # Only the left position i is absent on the unique right proof.
            assert p & ~q == 1 << i and (p & (15 << base)).bit_count() == 2
            assert ((p ^ q) & ~(15 << base)) == 0
            incidences += 1
        q0 = family[0]
        assert {(q & ~q0).bit_count() for q in family} == set(range(2*t))
    assert incidences == 12*t*6**(t-1)
    print("blocks", t, "forced full entries", incidences, "projected", 12*t)


if __name__ == "__main__":
    for t in [1, 2]:
        dag(t)
    for t in range(1, 7):
        counts(t)
