"""Finite controls for the expanded code, simultaneous and selected comparisons."""
from itertools import combinations, product
from random import Random


def le(x, y):
    return all(a <= b for a, b in zip(x, y))


def subsets(universe):
    for k in range(2, len(universe)+1):
        for s in combinations(universe, k):
            if len({i[-1] for i in s}) == 2:
                yield s


def compile_codes(rows):
    # A row is (selector, side tuple, sign).
    cells = {}
    for p, a, bit in rows:
        cells.setdefault((p, *a), set()).add(bit)
    levels = {}
    for v in sorted(cells):
        levels[v] = max((l + (u[0] < v[0] and 1 in cells[u] and 0 in cells[v])
                         for u, l in levels.items() if le(u, v)), default=0)
    F = 1 + max(l for v, l in levels.items() if 0 in cells[v])
    # Independent recurrence on distinct expanded codes.
    sends = {(2*p+s, *a): 2*levels[p, *a]+s for p, a, s in rows}
    falls = {}
    for u in sorted(sends):
        falls[u] = max((d + (v[0] % 2 > u[0] % 2)
                        for v, d in falls.items() if le(v, u)), default=0)
    assert max(falls.values()) + 1 == F

    def extend(x):
        return max((v for u, v in sends.items() if le(u, x)), default=0)

    return F, sends, extend


def lookup(F, test):
    h = (F-1).bit_length()
    flags = [True]
    for i in reversed(range(h)):
        targets = [2*((2*j+1) << i) for j, on in enumerate(flags) if on]
        assert len(targets) == 1
        go = test(targets[0])
        flags = [on and side for on in flags for side in (not go, go)]
    assert sum(flags) == 1
    level = flags.index(True)
    return 2*level + test(2*level+1)


def vectors():
    count = decisions = 0
    for s in subsets(list(product(range(2), product(range(2), repeat=2), range(2)))):
        count += 1
        F, sends, extend = compile_codes(s)
        for x, v in sends.items():
            got = lookup(F, lambda target: extend(x) >= target)
            assert got == v and got % 2 == x[0] % 2
            decisions += 1
    print(f"vector tables={count}, simultaneous decisions={decisions}")


def query(k, z, compare, garbage):
    # Endpoints use the prefix chosen by tentative producers. Supplies and
    # producer bits after the first equal pair can have arbitrary effects.
    prefix = 0
    live = True
    cuts = []
    for i in reversed(range(k)):
        end = ((2*prefix+1) << (i+1))-1
        supply = compare(end)
        d = ((z if live else garbage) >> (i+1)) & 1
        cuts.append((d, supply))
        live = live and (supply != d)
        prefix = 2*prefix+d
    bit = (z if live else garbage) & 1
    y = compare(2*prefix) or (bit and compare(2*prefix+1))
    if not live:
        # Even a wrong terminal (e.g. corrupted indicators) must be masked.
        y = garbage & 1
    for d, supply in reversed(cuts):
        y = (d and supply) or ((d or supply) and y)
    assert y == compare(z)
    return y


def scalar():
    rng = Random(1976)
    count = decisions = 0
    for k in (1, 2, 3):
        universe = [(p, (z,), z % 2)
                    for p in range(3) for z in range(2 << k)]
        cases = subsets(universe) if k == 1 else [
            [u for u in universe if rng.randrange(2)] for _ in range(80)]
        for s in cases:
            if len({u[-1] for u in s}) < 2:
                continue
            count += 1
            F, sends, extend = compile_codes(s)
            assert F <= 1 << k
            for (a, z), v in sends.items():
                values = [extend((a, t)) for t in range(2 << k)]
                assert values == sorted(values)
                for garbage in range(2 << k):
                    got = lookup(F, lambda target:
                                 query(k, z, lambda t: values[t] >= target, garbage))
                    assert got == v and got % 2 == z % 2
                    decisions += 1
    print(f"scalar tables={count}, selected decisions={decisions}")


def widths():
    checked = 0
    for D in range(2, 201):
        for m in range((D-1)//8+1):
            starts = [8*i for i in range(m)] + list(range(8*m, D-1, 7))
            # Both signs through D-2. The final positive-only ranks cannot
            # force a fall but can be in the final block.
            s = [(r//7, (2*sum(a <= r for a in starts[1:])+bit,), bit)
                 for r in range(D+1) for bit in range(int(r >= D-1), 2)]
            # Omit duplicate rows of the two coordinate projections.
            assert compile_codes(set(s))[0] == len(starts)
            checked += 1
    print(f"mixed partitions={checked}")


if __name__ == '__main__':
    vectors()
    scalar()
    widths()
