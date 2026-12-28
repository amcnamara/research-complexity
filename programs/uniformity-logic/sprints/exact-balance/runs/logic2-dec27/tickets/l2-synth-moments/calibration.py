"""Run the earlier pointed reader on both branches, then check exact ratios.

These are specified finite fixtures. No acceptance or graph search.
"""
from dataclasses import replace
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "l2-clock-mass"))
from count import decorations, fixture, graph, labels, positions, refine, rule, size, voters
from ports import need


def unit(here, left, right, down, up):
    # Same cuts, signs and digit fields. Give every cell one history value.
    need(here.data == fixed)
    need(here.x == up.x and here.y == right.y)
    for start, end, s, t in ((here.x, right.x, here.sign, right.sign),
                             (here.y, up.y, -here.sign, -up.sign)):
        need(not start or s <= 0)
        if end:
            need(s >= 0)
        else:
            need((s, t) in ((-1, -1), (-1, 0), (0, 1), (1, 1)))
    d, p, q, a, b = here.digit
    if not right.x:
        need((p, q, b) == right.digit[1:4])
    if not up.y:
        need(p*d-q*up.digit[0] == b-a)


fixed = labels(2)[0].data


def core(g):
    ids = {v: i for i, v in enumerate(x for x in range(len(g)) if g[x])}
    return [{ids[y] for y in g[x]} for x in ids]


def check_graphs():
    table = fixture(1)[1]
    table[2] = table[0]       # same effect, two stored instruction indices
    table[3] = (0, None, None)
    check = rule(table)
    first = [replace(labels(1)[0], data=(3, *labels(1)[0].data[1:]))]
    second = labels(2)
    duplicate = [replace(x, data=(2, *x.data[1:])) if x.y else x for x in second]
    refs = [[replace(x, data=fixed) for x in a] for a in [first, second]]
    mismatch = [refs[1][0], second[1], second[2], refs[1][3]]
    other = [replace(refs[0][0], digit=(6, 1, 3, 2, -1))]
    fixtures = [first, second, duplicate, *refs, mismatch, other]
    alphabet = list(dict.fromkeys(x for a in fixtures for x in a))
    c = size(10 + len(alphabet))

    def gated(g):
        if sum(not ns for ns in g) == 1:
            return voters(g, alphabet, check, 1)
        return voters(g, alphabet, unit, 2)

    assert not gated([{1}, {0}, set(), set()])
    valid, bad = [], 1
    for a, mode in [(first, 1), (second, 1), (duplicate, 1),
                    (refs[0], 2), (refs[1], 2), (other, 2)]:
        h, v = positions(1 if len(a) == 1 else 2)
        for seed in [2, 67]:
            g, yes = graph(a, h, v, alphabet, mode, mode, seed)
            assert len(g) == 2*c*len(a)+2*(mode-1)
            assert gated(g) == yes and 2*len(yes) == len(g)
            assert len(g)-len(core(g)) == mode
            valid.append(core(g))
    # Joint refinement forces every nonisolated vertex to be fixed.
    hist = refine(valid)
    assert all(x == y for x, y in zip(hist[::2], hist[1::2]))
    assert all(x != y for j, x in enumerate(hist[::2]) for y in hist[::2][:j])
    for a, mode, iso in [(mismatch, 2, 2), (first, 1, 2), (refs[0], 2, 1),
                         (refs[1], 2, 3), (refs[1], 2, 0), (second, 1, 3)]:
        h, v = positions(1 if len(a) == 1 else 2)
        g, _ = graph(a, h, v, alphabet, mode, iso, 52)
        assert 2*len(gated(g)) != len(g)
        bad += 1
    print("balanced fixtures, rejected controls, fixture scale", len(valid), bad, c)
    return c


def check_ratios(c):
    trials = 0
    for s in range(1, 4):
        a = decorations(s)
        n = 2*c*s*s
        assert (n+2) % (2*c) == 2
        ref = factorial(n+2)*a//2
        base = factorial(n)*a
        for h in (0, 1, 2, 3, 7, 1088, 16448, 2**93+5):
            num = (n+1)*(n+2)*base*h
            assert divmod(num, 2*ref) == (h, 0)
            if h:
                assert num//ref == 2*h   # omitting the swap doubles the answer
            trials += 1
    print("ratio tests with actual decoration counts", trials)


def check_packing():
    from itertools import product
    from moments import powers
    from collections import Counter

    def pack(words, r, k, p):
        # Integer histogram arithmetic, not a simulation.
        U = r+1+k*p
        answer = powers(Counter(words), k)
        f = sum(x << (j*U) for j, x in enumerate(answer))
        value = f
        for x in answer:
            value, digit = divmod(value, 1 << U)
            assert digit == x
        assert value == 0
        return f

    tests = 0
    for r in range(3):
        for words in product(range(5), repeat=2**r):
            for k in range(6):
                pack(words, r, k, 2)
                tests += 1
    # A one-bit reduction in width loses the endpoint on the full population.
    assert powers({4: 4}, 3)[3] == 1 << (2+3*2)
    x, y = [0]*45+[4]*20+[16]*63, [1]*64+[16]*64
    assert pack(x, 7, 2, 4) == pack(y, 7, 2, 4)
    assert pack(x, 7, 3, 4) != pack(y, 7, 3, 4)
    assert powers(Counter(x), 2)[2] != sum(x)**2
    print("fixed-width packing tests", tests)


def check_pairs():
    times = set()
    for r in range(1, 51):
        for q in range(r+1):
            i = 1+(r+q)*(r+q+1)//2+q
            t = 2*i+3+(i+2)**7
            assert t not in times
            times.add(t)
    print("distinct times (illustrative exponent)", len(times))


if __name__ == "__main__":
    check_ratios(check_graphs())
    check_pairs()
    check_packing()
