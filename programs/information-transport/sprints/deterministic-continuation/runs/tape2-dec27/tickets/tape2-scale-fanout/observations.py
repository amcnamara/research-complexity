"""Finite tests of distinct-output counting and of one fixed nested pair."""
from itertools import combinations, product


def families():
    # Four coordinates, 16 words. A family is a 16-bit indicator.
    coords = (1, 2, 4, 8)
    words = range(16)
    cylinders = []
    for mask in words:
        cylinders.append([sum(1 << w for w in words if w & mask == pattern)
                          for pattern in words if pattern & mask == pattern])
    tight = 0
    for family in range(1 << 16):
        shatters = [all(family & row for row in patterns) for patterns in cylinders]
        vertices = [i for i in coords if shatters[i]]
        cliques = sum(all(shatters[i] for i in words
                          if i & m == i and 0 < i.bit_count() <= 2)
                      for m in words)
        later = [sum(shatters[i | j] for j in vertices if j > i) for i in vertices]
        assert family.bit_count() <= sum(shatters) <= cliques
        assert cliques <= 1 + sum(2**d for d in later)
        tight += family.bit_count() == cliques
        if family == sum(1 << w for w in words if w.bit_count() <= 2):
            assert family.bit_count() == 11 and cliques == 16
    print('four-coordinate families', 1 << 16, 'meeting clique bound', tight)


def bits(n):
    return product((0, 1), repeat=n)


def nested():
    # v = x OR a, output = (v AND b) OR (x AND y). T has y=1.
    # Order of eligible pins is x into v, v into AND, x into AND.
    addresses = list(bits(4))
    terminal = [w for w in addresses if w[-1]]
    other = [w for w in addresses if not w[-1]]

    def fixed(w, mask, guessed=None):
        x, a, b, y = w
        gx = x if guessed is None else guessed[0]
        v = (0 if mask[0] else gx) | a
        gv = v if guessed is None else guessed[1]
        out = ((0 if mask[1] else gv) & b) | ((0 if mask[2] else gx) & y)
        return out, (x, v)

    def relaxed(probe):
        # Independent column sets at the three pins, common across rows.
        x, a, b, y = zip(*probe)
        zero = (0,) * len(probe)
        v = {tuple(i | j for i, j in zip(t, a)) for t in (x, zero)}
        left = {tuple(i & j for i, j in zip(t, b)) for t in v | {zero}}
        right = {tuple(i & j for i, j in zip(t, y)) for t in (x, zero)}
        return {tuple(i | j for i, j in zip(l, r)) for l in left for r in right}

    records = set()
    for mask in bits(3):
        for w in addresses:
            out, sources = fixed(w, mask)
            accepted = []
            for guess in bits(2):
                answer, seen = fixed(w, mask, guess)
                if seen == guess:
                    accepted.append((answer, seen))
            assert accepted == [(out, sources)]
        if not any(fixed(w, mask)[0] for w in other):
            records.add(tuple(fixed(w, mask)[0] for w in terminal))
    assert records == {(0,) * 8, tuple(w[0] for w in terminal)}

    count = 0
    for size in (1, 2):
        for inds in combinations(range(8), size):
            front = [terminal[i] for i in inds]
            actual = {tuple(row[i] for i in inds) for row in records}
            for extra in [()] + [(w,) for w in other]:
                probe = front + list(extra)
                cols = relaxed(probe)
                exact = {tuple(fixed(w, m)[0] for w in probe) for m in bits(3)}
                assert exact <= cols
                projected = {c[:size] for c in cols if not any(c[size:])}
                assert actual <= projected
                count += 1
    w = (0, 1, 1, 1)
    z = (0, 1, 1, 0)
    assert relaxed([w]) == {(0,), (1,)}
    assert {a for a, b in relaxed([w, z]) if b == 0} == {0}
    print('nested masks', 8, 'rows per mask', 16, 'probes', count,
          'supported tables', len(records))


def hazards():
    # Use 0,1,2 for zero, unknown, one. Both formulas have a ternary star.
    for p in (0, 1, 2):
        shared = min(p, 2)
        assert max(p, 2-p) == max(shared, 2-shared) == (1 if p == 1 else 2)
    independent = {max(l, 2-r) for l, r in product((0, 2), repeat=2)}
    linked = {max(j, 2-j) for j in (0, 2)}
    assert independent == {0, 2} and linked == {2}
    print('one-hazard controls, numbers of Boolean outputs', len(independent), len(linked))


if __name__ == '__main__':
    families()
    nested()
    hazards()
