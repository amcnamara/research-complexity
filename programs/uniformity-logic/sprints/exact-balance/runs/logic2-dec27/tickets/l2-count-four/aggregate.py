"""Sum the full signed network polynomial via nine populations of objects.

The input is a site count, with no supplied network, width bound or prime.
The direct check uses explicit subsets only on networks of order 4 and 6.
"""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from math import factorial

from patches import assemble


TYPES = [(0,)*(k-r)+(1,)*r for k in (1, 2, 3) for r in range(k+1)]
ZERO = (0,)*len(TYPES)


def plus(a, b):
    return tuple(x+y for x, y in zip(a, b))


def choices():
    """One labelled site. The three positions are distinct."""
    options = Counter()
    for bits in product((0, 1), repeat=3):
        j = sum(bits)
        power = 4-j*(j-1)//2-int(j == 3)
        sign = (-1)**j

        def emit(group, loop=False):
            obj = [(b,) for i, b in enumerate(bits) if i not in group]
            wt, deg = sign, power
            if loop:
                a, b = group
                wt = -wt
                deg += 2-2*bits[a]*bits[b]
            elif group:
                obj.append(tuple(sorted(bits[i] for i in group)))
            options[tuple(obj.count(k) for k in TYPES), deg] += wt

        emit(())
        for pair in combinations(range(3), 2):
            emit(pair, True)
            emit(pair)
        emit((0, 1, 2))
    return [(m, deg, wt) for (m, deg), wt in options.items() if wt]


@cache
def match(m):
    if m == ZERO:
        return ((0, 1),)
    i = next(i for i, v in enumerate(m) if v)
    rest = list(m)
    rest[i] -= 1
    a = TYPES[i]
    k = len(a)
    res = Counter()
    for j, count in enumerate(rest):
        if not count or len(TYPES[j]) != k:
            continue
        rest[j] -= 1
        rem = match(tuple(rest))
        rest[j] += 1
        for b in permutations(TYPES[j]):  # keep repeats = distinct bijections
            power = 2*k-2*sum(x*y for x, y in zip(a, b))
            factor = count*(0, 1, -1, 2)[k]
            for deg, wt in rem:
                res[deg+power] += wt*factor
    return tuple((k, val) for k, val in res.items() if val)


def signed(max_sites):
    """Return signed polynomials on labelled sites before twists or reallocation."""
    opts = choices()
    table = {(ZERO, 0): 1}
    for t in range(1, max_sites+1):
        nxt = Counter()
        for (m, d), x in table.items():
            for obj, power, wt in opts:
                nxt[plus(m, obj), d+power] += x*wt
        table = {k: v for k, v in nxt.items() if v}
        if t % 2:
            continue
        final = Counter()
        for (m, d), x in table.items():
            for deg, wt in match(m):
                final[d+deg] += x*wt
        assert all(x % 6**t == 0 for x in final.values())
        poly = {j: x//6**t for j, x in final.items() if x}
        assert all(0 <= j <= 7*t for j in poly) and sum(poly.values()) == 0
        norm = factorial(7*t)*2**(3*t//2)//factorial(t)
        yield t, poly, {j: norm*x for j, x in poly.items()}, len(table)


def literal(h):
    """Direct signed coverage of vertex sets in one explicit network."""
    _, faces = assemble(h, [0]*len(h))
    masks = [sum(1 << x for x in vs) for vs in faces.values()]
    poly = Counter()

    def visit(i, seen, wt):
        if i == len(masks):
            poly[seen.bit_count()] += wt
            return
        visit(i+1, seen | masks[i], wt)
        visit(i+1, seen, -wt)

    visit(0, 0, 1)
    return poly


def run(tmax=6):
    k4 = list(combinations(range(4), 2))
    bip = list(product(range(3), range(3, 6)))
    prism = list(combinations(range(3), 2))+list(combinations(range(3, 6), 2))
    prism += [(i, i+3) for i in range(3)]
    # Complements on six sites are either a six-cycle or two triangles.
    want = {2: Counter(), 4: literal(k4)}
    six = Counter()
    for count, h in ((10, bip), (60, prism)):
        for exp, wt in literal(h).items():
            six[exp] += count*wt
    want[6] = six
    for t, poly, labelled, size in signed(tmax):
        if t in want:
            assert Counter(poly) == want[t]
        print(t, "sites", size, "states", len(poly), "nonzero terms",
              "empty", poly.get(0, 0), "middle", poly.get(7*t//2, 0),
              "bits after labelling", max((x.bit_length() for x in labelled.values()), default=0),
              flush=True)


if __name__ == "__main__":
    run()
