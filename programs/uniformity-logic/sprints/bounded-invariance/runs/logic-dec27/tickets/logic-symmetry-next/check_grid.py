"""Specified accepting tables, mutations, and two necessary guard clauses."""

from itertools import permutations

from direct import adapt, compile_machine
from grid import Grid
from machine import Machine
from geometry import block, model
from replay import example, supplied


def extra_cycles(first, repeat):
    """A real zero-step accepting block and a second horizontal component.

    The extra cells are entirely top and bottom, neither left nor right.
    They have no origin, marks or heads and carry the accepting STOP.
    """
    honest = block([1, 1, 1, 1] + [1, 1, 1, 0, 1, 0])
    other = block([0, 0, 1, 1] + [0]*6)
    k = len(honest)
    cycle = [i*k+j for i in range(1, repeat+1) for j in other]
    edges = set(zip(honest, honest[1:])) | set(zip(cycle, cycle[1:]+cycle[:1]))
    n = k*(repeat+1)
    order = list(range(k, n)) + list(range(k)) if first else list(range(n))
    return n, edges, order


def check():
    start = compile_machine(Machine(1, 1, 0, (0,), ()))
    assert start.violations(0, [])
    n, e = model([[[1, 1, 1, 0, 1, 0]]])
    assert n == start.width and not start.violations(n, e)
    assert "cover" in start.violations(n, e, [1, 0] + list(range(2, n)))
    assert start.violations(*extra_cycles(False, 1)) == {"endpoint"}
    assert start.violations(*extra_cycles(True, 1)) == {"shift"}
    # With five extra blocks, cardinality even mimics a one-step model.
    n, e, order = extra_cycles(True, 5)
    assert n == 6*start.width and start.violations(n, e, order) == {"shift"}

    g = adapt(Grid(4))
    wraps = 0
    for height in range(1, 6):
        for width in (1, 2, 3):
            area = [[[] for _ in range(width)] for _ in range(height)]
            for perm in permutations(range(1, height)):
                n, e = model(area, perm)
                expected = set() if tuple(sorted(perm)) == perm else {"wrap"}
                assert g.violations(n, e) == expected
                wraps += 1

    hist = compile_machine(example)
    for alt in (False, True):
        words = supplied(alt)
        n, e = model(words)
        assert not hist.violations(n, e)
        assert "cover" in hist.violations(n, e, [1, 0] + list(range(2, n)))
        assert hist.violations(*model(words, (2, 1))) == {"wrap"}
    bad = [supplied()[0], *supplied(True)[1:]]
    assert hist.violations(*model(bad)) == {"state link"}

    # Preserve E, within-column adjacency, and the complete history.
    # Reorder whole columns in S. Only the replacement guard can detect it.
    n, edges = model(supplied())
    stride = 3 * hist.width
    assert n == 5*stride
    tally = {}
    for perm in permutations(range(5)):
        order = [j*stride+r for j in perm for r in range(stride)]
        failed = hist.violations(n, edges, order)
        assert failed <= {"shift", "endpoint"}
        assert (not failed) == (list(perm) == list(range(5)))
        key = tuple(sorted(failed))
        tally[key] = tally.get(key, 0)+1
    print("Two disjoint components, immediate acceptance, two indexed histories,")
    print("rank exchanges and state splice checked.")
    print("Row-link permutations", wraps, "column permutations", tally)
    print("Parsed characters", hist.check_printing())


if __name__ == "__main__":
    check()
