"""Two boundary checks, on supplied examples only."""

from check_grid import extra_cycles
from direct import compile_machine
from grid import Sentence
from machine import Machine


def path(order):
    return set(zip(order, order[1:]))


def check():
    # Orders are interchangeable by renaming. Exercise each adjacent
    # exchange with every ordered pair as the arguments of the S atom.
    trials = 0
    for n in range(2, 11):
        vertices = list(range(n))
        edges = path(vertices)
        for a in range(n-1):
            b = a+1
            swapped = vertices.copy()
            swapped[a], swapped[b] = b, a
            target = path(swapped)
            for x in vertices:
                for y in vertices:
                    replacement = (
                        ((x, y) in edges and x not in (a, b) and y not in (a, b))
                        or ((x, a) in edges and y == b)
                        or (x == b and y == a)
                        or (x == a and (b, y) in edges))
                    assert replacement == ((x, y) in target)
                    trials += 1
    print(trials, "pair comparisons under adjacent swaps")

    # A misuse of the semantic premise. Replace the genuine auxiliary
    # traversal by a path on the honest block plus a cycle on the extra one.
    hist = compile_machine(Machine(1, 1, 0, (0,), ()))
    k = hist.width
    n, e, good_order = extra_cycles(False, 1)
    assert n == 2*k
    assert hist.violations(n, e, good_order) == {"endpoint"}
    malformed = path(list(range(k))) | path(list(range(k, n)) + [k])
    assert len({x for x,y in malformed}) == len({y for x,y in malformed}) == n-1
    # Deliberately bypass the permutation API for this one raw-relation test.
    assert not Sentence.violations(hist, n, e, malformed)
    print("The path plus cycle is rejected with the genuine successor and")
    print("passes on a malformed auxiliary relation with one source and sink.")


if __name__ == "__main__":
    check()
