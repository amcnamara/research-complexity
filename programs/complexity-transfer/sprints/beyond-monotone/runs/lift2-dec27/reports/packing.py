"""Replay the restriction and the fixed-word comparison from packing.md.

Use four vertex-disjoint edges in an eight-cycle. Every stage has a different
exterior, and the last active edge touches the first. No expander input here.
"""
from itertools import product


def restrictions():
    vertices = range(8)
    edges = [(i, (i + 1) % 8) for i in vertices]
    incidence = [[i for i, e in enumerate(edges) if w in e] for w in vertices]
    ports = [(w, t) for w in vertices for t in product(range(2), repeat=2)]
    count = 0
    for charge in product(range(2), repeat=8):
        if sum(charge) % 2 == 0:
            continue
        for choices in product(range(2), repeat=4):
            anchor = [0] * 8
            for i, value in enumerate(choices):
                anchor[2 * i] = value
            previous = None
            for step in range(4):
                active = 2 * step
                # Solve on the exterior path, starting immediately after
                # the active edge and leaving the first crossing bit zero.
                fixed = [0] * 8
                for j in range(2, 8):
                    w = (active + j) % 8
                    fixed[w] = charge[w] ^ fixed[w - 1]
                local = {w: charge[w] ^ sum(fixed[i] for i in incidence[w]) % 2
                         for w in edges[active]}
                assert sum(local.values()) == 1
                rows = []
                for bit in range(2):
                    a = anchor.copy()
                    a[active] = bit
                    row = {(w, t) for w, t in ports
                           if w > active + 1 or tuple(a[i] for i in incidence[w]) == t}
                    rows.append(row)
                    if previous is not None:
                        assert row <= previous
                for pair in product(range(2), repeat=2):
                    b = [(x, x) for x in fixed]
                    b[active] = pair
                    raw = {(w, t) for w, t in ports if sum(
                        b[i][j] for i, j in zip(incidence[w], t)) % 2 == charge[w]}
                    assert all((w, t) in raw for w, t in ports if w not in local)
                    col = {(w, t) for w, t in raw
                           if w >= active or tuple(anchor[i] for i in incidence[w]) == t}
                    if previous is not None:
                        assert col <= previous
                    for bit, row in enumerate(rows):
                        assert {w for w, _ in row - col} == {
                            w for w in local if pair[bit] != local[w]}
                        count += 1
                previous = rows[choices[step]]
    return count


def comparison():
    # Before and at first mismatch guards must complement the true word.
    # Later bits, including the cut output, are deliberately unconstrained.
    count = 0
    for k in range(6):
        words = list(product(range(2), repeat=k))
        for true in words:
            for proposed in words:
                end = next((i + 1 for i in range(k) if true[i] != proposed[i]), k)
                prefix = tuple(1 - b for b in true[:end])
                for rest in product(range(2), repeat=k - end):
                    guards = prefix + rest
                    for output in range(2):
                        result = output
                        for a, g in reversed(list(zip(proposed, guards))):
                            result = (g | result) if a else (g & result)
                        assert result == (output if true == proposed else true < proposed)
                        count += 1
    return count


if __name__ == "__main__":
    print("Stage pairs", restrictions())
    print("Comparison cases", comparison())
