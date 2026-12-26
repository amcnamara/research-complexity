"""Local stress tests for the linear reconstruction in raw clauses."""
from collections import Counter
from functools import lru_cache
from itertools import product
from consensus import bits, subsets, raw

# A proper region in a seven-bit cube. Three positions may remain
# unknown, with no row initially isolating coordinate 0 from 1 and 2.
M, N, D = 7, 6, 2
FULL = 2**N-1
ROWS = ((11, 4, 16, 32), (21, 2, 8, 32), (35, 4, 8, 16))
CELLS = sum(ROWS, ())


def profile(x, row):
    return tuple((x & c).bit_count() for c in row)


def colors(row):
    out = {}
    for c in sorted({profile(x, row) for x in subsets(FULL)}):
        barred = {color for b, color in out.items() if sum(b) == sum(c)
                  and sum(abs(i-j) for i, j in zip(b, c)) <= 2*D}
        out[c] = next(i for i in range(len(out)+1) if i not in barred)
    return out


@lru_cache(None)
def reference(guessed):
    useful = [j for j, e in enumerate(guessed) if not e]
    # Assign each known position to one unmarked cell.
    known, places = 0, {}
    for j in useful:
        places[j] = CELLS[j] & ~known
        known |= CELLS[j]
    unknown = FULL ^ known
    assert unknown.bit_count() < 2*D
    order = []
    while unknown:
        j = next(i for i, c in enumerate(CELLS) if (c & unknown).bit_count() == 1)
        v = CELLS[j] & unknown
        order.append((j, v))
        unknown ^= v
    return tuple(places.items()), tuple(order)


def combine(forms, coefficients):
    return tuple(sum(a*f[i] for a, f in zip(coefficients, forms)) % M
                 for i in range(N+1))


def affine(order, quotas):
    forms = {v: tuple(int(i == v.bit_length()) for i in range(N+1))
             for v in bits(FULL) if not any(v == w for _, w in order)}
    for j, v in order:
        others = [forms[w] for w in bits(CELLS[j] ^ v)]
        forms[v] = combine([(quotas[j],)+(0,)*N] + others, [1] + [-1]*len(others))
    return tuple(forms[v] for v in bits(FULL))


@lru_cache(None)
def available(cell, size, weights, y):
    # Actual local positive clauses for each possible residue.
    choices = [[] for _ in range(M)]
    for z in subsets(cell):
        if z.bit_count() == size:
            t = sum(a for a, v in zip(weights, bits(cell)) if v & z) % M
            choices[t].append(z)
    result = {i for i, ys in enumerate(choices) if all(c & y for c in raw(cell, ys))}
    return tuple(sorted(result))


def residues(y, expr, places, quotas):
    options = []
    for j, mask in places:
        if not mask:
            continue
        c = CELLS[j]
        weights = tuple(expr[v.bit_length()] if v & mask else 0 for v in bits(c))
        options.append(available(c, quotas[j], weights, y & c))
    return {(expr[0]+sum(values)) % M for values in product(*options)}


def trial(y, p, quotas, guess, stats):
    places, order = reference(guess)
    forms = affine(order, quotas)
    if {v for _, v in order} == {1, 2, 4}:
        stats["triple"] += 1
    def read(expr):
        vals = residues(y, expr, places, quotas)
        assert len(vals) == 1
        return next(iter(vals))
    z = [read(expr) for expr in forms]
    actual = [int(bool(y & v)) for v in bits(FULL)]
    if p == y.bit_count():
        assert z == actual
        stats["exact"] += 1
    else:
        stats["higher"] += 1
    valid = all(v in (0, 1) for v in z)
    present = all(v != 1 or a for v, a in zip(z, actual))
    sized = read(combine(forms, [1]*N)) == p
    stats["nonbinary"] += not valid
    stats["outside"] += valid and not present
    stats["wrong_size"] += valid and present and not sized
    weights = (4, 2, 3, 0, 5, 1)
    assert read(combine(forms, weights)) == sum(a*b for a, b in zip(weights, z)) % M
    if valid and present and sized:
        assert sum(z) == p and all(a <= b for a, b in zip(z, actual))
        stats["survive"] += 1


def run():
    stats = Counter()
    assert all(sum(row) == FULL and sum(c.bit_count() for c in row) == N for row in ROWS)
    for x in subsets(FULL):
        if 0 < x.bit_count() <= 2*D:
            assert any(2*sum(bool(c & x) for c in row) > x.bit_count() for row in ROWS)
    palettes = list(map(colors, ROWS))
    marks = [p for p in product((0, 1), repeat=4) if sum(p) <= D]
    patterns = [sum(g, ()) for g in product(marks, repeat=len(ROWS))]
    assert any(set(v for _, v in reference(g)[1]) == {1, 2, 4} for g in patterns)
    assert not any(c & 7 == 1 for c in CELLS)
    for y in subsets(FULL):
        counts = profile(y, CELLS)
        for guess in patterns:
            trial(y, y.bit_count(), counts, guess, stats)
        for p in range(max(0, y.bit_count()-D), y.bit_count()):
            possible = []
            for row, palette in zip(ROWS, palettes):
                cap = profile(y, row)
                fits = [b for b in palette if sum(b) == p and all(i <= j for i, j in zip(b, cap))]
                assert len({palette[b] for b in fits}) == len(fits)
                possible.append(fits)
            real = {profile(z, CELLS) for z in subsets(y) if z.bit_count() == p}
            for candidate in product(*possible):
                quotas = sum(candidate, ())
                stats["unrealized"] += quotas not in real
                guess = tuple(int(a < b) for a, b in zip(quotas, counts))
                trial(y, p, quotas, guess, stats)
    return stats


if __name__ == "__main__":
    print(run())
