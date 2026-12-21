"""Check the two menus against the actual threshold-broadcast selection."""
from itertools import product
from pathlib import Path
from random import Random
from runpy import run_path

parent = run_path(str(Path(__file__).with_name("j20-timing-threshold-broadcast.py")))
selection = parent["selection"]
rng = Random(102)


def trees(depth, width):
    if depth == 0:
        yield {()}
        return
    options = [set(), *trees(depth-1, width)]
    for subtrees in product(options, repeat=2**width):
        yield {()} | {(a,)+u for a,t in enumerate(subtrees) for u in t}


def verify(tree, b, w):
    last_whole = frozenset()
    whole_sets, first, terminal = set(), {}, {}
    M = len(tree)
    for x in product(range(2**w), repeat=b):
        u = max((v for v in tree if x[:len(v)] == v),key=len)
        all_cells = frozenset(selection(tree, x, w))
        whole = frozenset(c for c in all_cells if c[1] == 0)
        assert last_whole <= whole
        last_whole = whole
        whole_sets.add(whole)
        end = frozenset(c for c in all_cells if c[1] and c[0] == u)
        start = all_cells - end
        assert len(end) <= w and len(start) <= M+b*w
        # A choice of u and the cardinality of the nested set
        # suffice for the first projection. The next digit pins the last.
        assert first.setdefault((u,len(whole)),start) == start
        key = (u,x[len(u)]) if u != x else None
        assert terminal.setdefault(key,end) == end
        assert all(c[0] == u[:len(c[0])] and len(c[0]) < len(u)
                   for c in start if c[1])
    assert len(whole_sets) <= M+1
    assert len(first) <= M*(M+1)
    assert len(terminal) <= 1+M*(2**w)
    return 2**(w*b)


def thin_tree(b,w):
    retained = {()}
    level = [()]
    for _ in range(b):
        level = rng.sample([v+(j,) for v in level for j in range(2**w)], 3)
        retained.update(level)
    return retained


if __name__ == "__main__":
    total = exhaustive = 0
    for b,w in [(3,1),(2,2),(1,3)]:
        for tree in trees(b,w):
            total += verify(tree,b,w)
            exhaustive += 1
    stress = sum(verify(thin_tree(4,3),4,3) for _ in range(8))
    print("complete tree cases, exhaustive cuts, thin cuts",exhaustive,total,stress)
