"""Given histories and adverse cycle fixtures. No search or guessed labels."""

import sys

from check_blocks import expand, swap
from lift import Lift, Sentence, compile_undirected, undirected
from check_grid import extra_cycles
from geometry import model
from machine import Machine, Step


def blocks(n, links, word):
    k = len(word)
    edges = set()
    for x in range(n):
        edges.update(undirected([k*x+i for i in word]))
    for x, y in links:
        a, b = k*x+word[-1], k*y+word[0]
        edges.update(((a, b), (b, a)))
    return edges


def exercise(k):
    zero = Machine(1, 1, 0, (0,), ())
    stationary = Step(0, (0,), (0,), (0,), 1)
    one = Machine(1, 1, 0, (1,), (stationary,))
    start, c = compile_undirected(zero, k)
    step, d = compile_undirected(one, k)
    assert c == d == 33*k
    guard = Lift(k)
    word = guard.word

    for t, formula, table in [
        (0, start, [[[1, 1, 1, 0, 1, 0]]]),
        (1, step, [[[j == 1, j == 1-i, j == 1+i, 0, j == 1, i]
                   for j in range(3)] for i in range(2)]),
    ]:
        n, edges = model(table)
        assert n*k == c*(t+1)*(2*t+1)
        graph = blocks(n, edges, range(k))
        order = expand(k, range(n), word)
        assert not formula.violations(k*n, graph, order)
        assert formula.violations(k*n, graph, swap(k, order))
        if "--parse" in sys.argv:
            assert formula.characters() == formula.check_printing()
        print("accept and exchange", k, t, k*n, "expanded characters", formula.characters())

        if t == 0:
            # Same E, opposite reading. No distinguished endpoint.
            chain = [next(iter(set(range(n)) - {y for _, y in edges}))]
            while len(chain) < n:
                chain.append(dict(edges)[chain[-1]])
            path = expand(k, chain, tuple(range(k)))
            assert undirected(path) == graph
            flip = dict(zip(path, path[::-1]))
            other = [flip[i] for i in order]
            assert undirected(other) != undirected(order)
            assert not formula.violations(k*n, graph, other)
            assert not formula.violations(k*n, graph, order[::-1])
            assert formula.violations(k*n, graph, expand(k, range(n), word, 1))
            assert formula.violations(k*n, graph, expand(k, range(n), word, sum(
                1 << i for i in range(0, n, 2))))
            # Reverse the SOURCE successor. Block readings are unchanged.
            assert formula.violations(k*n, graph, expand(k, reversed(range(n)), word))
            # Corrupt one required bit, keeping both paths.
            _, corrupt = model([[[1, 1, 1, 0, 0, 0]]])
            assert formula.violations(k*n, blocks(n, corrupt, range(k)), order)
        else:
            table[-1][1][-1] = 0
            _, corrupt = model(table)
            assert formula.violations(k*n, blocks(n, corrupt, range(k)), order)

    # A genuine S, a graph path plus cycle. The local guard passes.
    for first in (False, True):
        n, links, traversal = extra_cycles(first, 1)
        graph = blocks(n, links, range(k))
        order = expand(k, traversal, word)
        assert not guard.violations(k*n, graph, order)
        failed = start.violations(k*n, graph, order)
        assert failed == {"source shift" if first else "source endpoint"}
        print("detached cycle", k, first, sorted(failed))

    # Deliberately violate the S promise, bypassing Lift.violations.
    # A path plus a cycle for both symbols fools the complete formula.
    fake = set(zip(range(32), range(1, 33)))
    fake.update(zip(range(33, 66), [*range(34, 66), 33]))
    assert not Sentence.violations(start, k*n, graph, blocks(n, fake, word))
    print("non-spanning auxiliary relation passes", k)


if __name__ == "__main__":
    exercise(3)
    exercise(4)
