"""The paid support branch on all three-element masks of nine labels."""
from itertools import combinations, product
from pathlib import Path
import sys

from fold import read

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]/"cc-marginal-coupling"))
from faces import clique, total, edge


def branch(r, y):
    k = 3*r
    if any(w < 0 for w in y.values()):
        return None
    adj = [set() for _ in range(k)]
    for (i, j), w in y.items():
        if w:
            adj[i].add(j)
            adj[j].add(i)
    active = [i for i in range(k) if adj[i]]
    for i in active:
        adj[i].add(i)
    pivots = next(((i, j) for i, j in combinations(active, 2)
                   if j not in adj[i]), tuple(active[:1]))
    witness = {}
    for i in pivots:
        A = frozenset(adj[i])
        if len(A) != r:
            return None
        # Read a forced weight for this test only. The physical lift uses
        # a private bounded real and the pair equations in switch.md.
        w = y[edge(i, next(iter(A-{i})))]
        witness[A] = w
    rebuilt = total(*((w, clique(A)) for A, w in witness.items()))
    return witness if rebuilt == {e: v for e, v in y.items() if v} else None


def run():
    masks = list(map(frozenset, combinations(range(9), 3)))
    binary, changed, paid = 0, 0, 0
    assert branch(3, {}) == {}
    for A in masks:
        assert branch(3, clique(A)) == {A: 1}
    for A, B in combinations(masks, 2):
        for a, b in [(1, 1), (1022, 1), (1, 1022), (1, 2**512-1)]:
            y = total((a, clique(A)), (b, clique(B)))
            if b == 1:
                y = {e: read(v+13, 13, 12) for e, v in y.items()}
                paid += 1
            assert branch(3, y) == {A: a, B: b}
            binary += 1
        # Keep all support bits, perturb one pair required by A alone.
        i = min(A-B)
        f = edge(i, min(A-{i}))
        altered = total((5, clique(A)), (3, clique(B)), (1, {f: 1}))
        assert branch(3, altered) is None
        changed += 1
    for tag in (0, 1):
        parity = [frozenset(2*i+v for i, v in enumerate(bits))
                  for bits in product((0, 1), repeat=3) if sum(bits) % 2 == tag]
        assert branch(3, total(*((1, clique(A)) for A in parity))) is None
    assert branch(3, {(0, 1): -1}) is None
    print("pure, weighted pairs, including signed replay, altered", len(masks),
          binary, paid, changed)


if __name__ == "__main__":
    run()
