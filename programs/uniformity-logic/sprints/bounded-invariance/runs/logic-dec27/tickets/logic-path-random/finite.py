"""All 12! orders for four concrete source tables. Group by start and move."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations

from traversal import calls, design, move, threshold
from fidelity import fidelity
from encoding import relabel


def tables():
    """Four tables in parallel, with reference expectations from exact orbit counts."""
    u, n = 4, 1 << 16
    perms = list(permutations(range(u)))
    path = sum(1 << (15-(4*i+i+1)) for i in range(3))
    halves = {relabel(u, path, p) for p in perms if p.index(0) < p.index(1)}
    assert len(halves) == 12
    values = bytearray(n)
    for g in range(n):
        loop = (g >> 15) & 1
        arc = (g >> 14) & 1
        mixed = (0, loop, arc)[g.bit_count() % 3]
        values[g] = int(g == path)+2*(g in halves)+4*loop+8*mixed

    ref = [Q(0)]*4
    unseen = set(range(n))
    while unseen:
        g = min(unseen)
        orbit = {relabel(u, g, p) for p in perms}
        unseen -= orbit
        for j in range(4):
            ones = sum((values[x] >> j) & 1 for x in orbit)
            ref[j] += Q(2*ones*(len(orbit)-ones), n*len(orbit))
    assert ref[:3] == [Q(46, 24*n), Q(12, n), Q(3, 8)]
    return values, ref


def main():
    d = design(4)
    assert d.steps == 2 and d.block == d.side**2*8*8
    values, ref = tables()
    pair = fidelity(4).pair
    data = bytearray(d.side**2)
    for i in range(d.width):
        g, h = pair(i)
        data[i] = values[g] ^ values[h]
    # Capping reduces one hit to two slots. Removing the cap gives four.
    counts = [sum(threshold(2, h, j, d.limit) for j in range(8)) for h in range(3)]
    assert counts == [0, 2, 4]
    assert [sum(threshold(2, h, j, 4) for j in range(8)) for h in range(3)] == [0, 4, 4]
    bins = Counter()
    for i, first in enumerate(data):
        for letter in range(8):
            second = data[move(d.side, i, letter)]
            bins[first, second] += 1
    # Independently route selected ranks through the actual decoder.
    for i in (0, 1, d.width-1, d.width, d.side**2-1):
        for letter in range(8):
            for t in range(8):
                z = (letter*d.side**2+i)*8+t
                pairs, j = calls(4, z)
                assert j == t
                for k in range(4):
                    h = sum((values[x] ^ values[y]) >> k & 1 for x, y in pairs)
                    mask = data[i] | data[move(d.side, i, letter)]
                    assert threshold(2, h, j, 4) == int(t < 4 and (mask >> k & 1))
                    assert threshold(2, h, j, d.limit) == int(t < 2*h)

    repeats, unused = divmod(d.total, d.block)
    assert sum(bins.values())*8*repeats + unused == d.total
    print(f"{d.total} orders, {repeats} complete blocks, {unused} unused")
    for k, name in enumerate(("one flip", "one balanced orbit", "loop", "mixed")):
        old = 4*repeats*sum(c for (x, y), c in bins.items() if (x | y) >> k & 1)
        accepts = 2*repeats*sum(c*(((x >> k) & 1)+((y >> k) & 1))
                                for (x, y), c in bins.items())
        assert accepts == 32*repeats*sum((x >> k) & 1 for x in data)
        p = Q(accepts, d.total)
        out = 2*p*(1-p)
        assert 0 < p <= Q(1, 2) and 0 < ref[k] <= Q(1, 2)
        raw = Q(old, d.total)
        print(f"{name}: reference {ref[k]}, accepts {accepts},"
              f" signed relative error {float(out/ref[k]-1):+.8f},"
              f" uncapped {float(2*raw*(1-raw)/ref[k]-1):+.8f}")


if __name__ == "__main__":
    main()
