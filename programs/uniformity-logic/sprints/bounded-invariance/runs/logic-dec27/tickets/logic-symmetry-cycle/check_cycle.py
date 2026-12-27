"""Direct finite tests of cycle.py on fixed structures and supplied texts."""

from itertools import permutations, product
from math import factorial
from pathlib import Path
from runpy import run_path
import sys

from cycle import Cycle, Sentence, circle

siblings = Path(__file__).resolve().parents[1]
matching = run_path(str(siblings / "logic-synth-matching" / "controls.py"))


def source(formula):
    # Reuse the directed encoding and decoder, replacing the letter table.
    fmt = matching["Format"](1)
    fmt.codes = formula.codes
    fmt.letters = {p: i for i, p in enumerate(fmt.codes)}
    fmt.l, fmt.k, fmt.scale = formula.m, formula.m+2, formula.scale
    return fmt


def readings(order):
    for p in (order, order[::-1]):
        for i in range(len(p)):
            yield p[i:] + p[:i]


def endpoints(mate, m):
    # Compute the outward sequences independently using circular indexing.
    n = len(mate)
    out = []
    for x, y in enumerate(mate):
        d = (x-y) % n
        if d not in (1, n-1):
            continue
        u = [mate[(x+d*j) % n] for j in range(1, m+1)]
        if any(min((a-u[0]) % n, (u[0]-a) % n) == m-1 for a in u):
            out.append(x)
    return out


def small():
    g = Cycle(1)
    fmt = source(g)
    mate = fmt.encode((0,), (0,))
    assert endpoints(mate, 3) == [1]
    old = matching["Format"](2).encode((0,), (0,))
    assert endpoints(old, 3) == [0, 1]  # Both sides look forward.
    assert g.failures(range(8), set(enumerate(old)))
    if "--parse" in sys.argv:
        print("single letter parsed", g.check_printing())

    # On rank matchings, compare against the entire dihedral orbit of the code.
    orbit = {tuple(p.index(mate[i]) for i in p) for p in readings(list(range(8)))}
    assert len(orbit) == 16
    examined = 0
    for size in (4, 6, 8, 10):
        for m in matching["perfect"](size):
            failed = g.failures(range(size), set(enumerate(m)))
            assert (not failed) == (tuple(m) in orbit)
            examined += 1
    print("rank matchings", examined, "accepted", len(orbit))

    # On ONE fixed matching, take one list per undirected cycle, using the
    # least label first and comparing the second label with the last.
    edges = set(enumerate(mate))
    forward = list(range(8))
    assert all(not g.failures(p, edges) for p in readings(forward))
    hits = tested = 0
    for p in permutations(range(1, 8)):
        if p[0] < p[-1]:
            hits += not g.failures((0,)+p, edges)
            tested += 1
    assert hits == 2**4*factorial(4) and tested == factorial(7)//2
    print("fixed matching", hits, "of", tested, "cycles,", 16*hits, "true lists")

    for wrong in [edges - {(0, 1)}, edges | {(0, 0)}, edges | {(0, 2), (2, 0)},
                  edges - {(0, 1), (1, 0)}]:
        assert g.failures(forward, wrong)
    assert g.failures(range(3), set())

    # Two separate A,B pairs on one legal circle. Cutting both leaves the
    # rest of the source guard satisfied on a union of two lists.
    twice = edges | {(i+8, j+8) for i, j in edges}
    assert g.failures(range(16), twice) == {"one cut"}
    # Deliberately weaken the S promise. On two extra points of the text,
    # put their first blocks in one extra cycle and their seconds in another.
    thrice = twice | {(i+16, j+16) for i, j in edges}
    fake = (circle(range(8)) | circle([*range(8, 13), *range(16, 21)])
            | circle([*range(13, 16), *range(21, 24)]))
    assert not Sentence.violations(g, 24, thrice, fake)
    print("alternating fragments require one cut, fake cycle cover passes")


def texts():
    count = 0
    for q, n in ((1, 4), (2, 3), (4, 2), (8, 2)):
        g = Cycle(q)
        fmt = source(g)
        order = list(range(n*fmt.scale))
        for perm in permutations(range(n)):
            for letters in product(range(q), repeat=n):
                mate = fmt.encode(letters, perm)
                assert endpoints(mate, g.m) == [i*fmt.k+1 for i in range(n)]
                assert fmt.guard(mate) == (letters, matching["path"](range(n)),
                                            matching["path"](perm))
                edges = set(enumerate(mate))
                assert not g.failures(order, edges)
                # Exchange endpoints of one matched pair. This changes the
                # cycle relation while applying an automorphism of the graph.
                assert not g.failures([1, 0]+order[2:], edges)
                assert g.failures([0, 2, 1]+order[3:], edges)
                count += 1
    print("texts and two exchanges each", count)


if __name__ == "__main__":
    small()
    texts()
