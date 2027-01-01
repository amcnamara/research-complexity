"""Integer checks on fixed binary label families for the exact trace payment."""


def g(j):
    return (j-1)*(j-2)//2


def pay(s):
    value = 2*(s-1)**2 - 1 - (-1)**s
    assert value == 2*s*(s-2)+2*(s % 2) >= 0
    return value


def control():
    columns = entries = extra = terms = 0
    for labels in ((1, 2, 7, 4), (1, 2, 3, 4, 8, 16, 32, 64, 128),
                   (1, 2, 3, 4, 5, 6, 7, 8, 16), (1, 2, 4, 8, 16, 32, 64)):
        size = 1 << len(labels)
        colours = range(1 << max(labels).bit_length())
        totals = []
        for mask in range(size):
            colour = 0
            for i, label in enumerate(labels):
                if mask >> i & 1:
                    colour ^= label
            totals.append(colour)
        parity_sets = [sum(1 << i for i, v in enumerate(labels)
                           if (v & c).bit_count() % 2) for c in colours]
        row_pay = [[pay((a & z).bit_count()) for z in parity_sets] for a in range(size)]
        for w in range(size):
            outside = {totals[a] for a in range(size) if not a & w}
            if any(totals[a] in outside for a in range(size)
                   if (a & w).bit_count() in (1, 2)):
                continue
            columns += 1
            eligible = [c for c in colours if not parity_sets[c] & ~w]
            n = len(eligible)
            assert n * len(outside) == len(colours)
            for a in range(size):
                j = (a & w).bit_count()
                h = int(totals[a] in outside)
                counts = [(a & parity_sets[c]).bit_count() for c in eligible]
                assert 2*sum(counts) == n*j
                assert 4*sum(s*s for s in counts) == n*j*(j+1)
                assert sum((-1)**s for s in counts) == n*h
                assert n*h + sum(row_pay[a][c] for c in eligible) == n*g(j)
                entries += 1
                extra += h and j >= 3
                terms += n
    assert extra > 0
    print('columns, entries, marked high hits, functional terms', columns, entries, extra, terms)


if __name__ == "__main__":
    control()
