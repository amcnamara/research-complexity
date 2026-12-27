"""Transport two supplied accepting histories to a single undirected graph."""

from check_blocks import expand, swap
from lift import compile_undirected, undirected
from geometry import model
from replay import example, supplied


def reading(table, word):
    n, links = model(table)
    first, = set(range(n)) - {j for _, j in links}
    advance = dict(links)
    positions = [first]
    for _ in range(n-1):
        positions.append(advance[positions[-1]])
    assert sorted(positions) == list(range(n))
    # Put the entire graph on the fixed path with edges between i and i+1.
    k = len(word)
    graph = expand(k, positions, tuple(range(k)))
    rank = {x: i for i, x in enumerate(graph)}
    return [rank[x] for x in expand(k, range(n), word)]


def check():
    formula, scale = compile_undirected(example)
    n = scale*3*5
    assert n == 2295
    fixed = undirected(range(n))
    lists, relations = set(), set()
    for alt in (False, True):
        order = reading(supplied(alt), formula.word)
        for p in (order, [n-1-x for x in order]):
            assert not formula.violations(n, fixed, p)
            assert formula.violations(n, fixed, swap(3, p))
            assert undirected(p) == undirected(p[::-1])
            relations.add(frozenset(undirected(p)))
            lists.update((tuple(p), tuple(p[::-1])))
            print("history", int(alt), "first vertex", p[0], "exchange rejected")
    assert len(relations) == 4 and len(lists) == 8
    broken = [supplied()[0], *supplied(True)[1:]]
    failed = formula.violations(n, fixed, reading(broken, formula.word))
    assert failed == {"source state link"}
    print(n, "vertices,", len(relations), "true examples,", len(lists), "lists, splice rejected")


if __name__ == "__main__":
    check()
