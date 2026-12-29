"""Finite graph and order controls. Run from this directory with Python -B."""

from itertools import combinations, combinations_with_replacement
from random import Random

from faces import analyze

rng = Random(319)


def components(n, edges):
    sets = [{u} for u in range(n)]
    for u, v in edges:
        joint = sets[u] | sets[v]
        for i in joint:
            sets[i] = joint
    return {frozenset(s) for s in sets}


def bridge_free(n, edges):
    edges = list(edges)
    count = len(components(n, edges))
    return components(n, [e for j, e in enumerate(edges)
                          if len(components(n, edges[:j] + edges[j+1:])) == count])


def graph_control():
    # Subdivided prism including two independent path restorations.
    H = [(a+i, a+(i+1) % 5) for a in (0, 5) for i in range(5)]
    H += [(i, i+5) for i in range(5)]
    n = 10
    checked = failed_hypothesis = restored = 0
    for damaged_count in range(4):
        for damaged in combinations(H, damaged_count):
            other = [e for e in H if e not in damaged]
            C = max(bridge_free(n, other), key=len)
            # Every original nontrivial cut in the prism has size >= 3.
            assert n-len(C) <= 5*len(damaged)
    for _ in range(1500):
        edges, paths, j = [], [], n
        for a, b in H:
            nodes = [a] + list(range(j, j + rng.randrange(3))) + [b]
            j += len(nodes)-2
            paths.append(list(range(len(edges), len(edges) + len(nodes)-1)))
            edges.extend(zip(nodes, nodes[1:]))
        h = rng.choice([1, 2, 3])
        block = list(range(j))
        for a, b in rng.sample(edges, len(edges)):
            if block[a] != block[b] and block.count(block[a]) + block.count(block[b]) <= h:
                block = [block[a] if v == block[b] else v for v in block]
        fixed = set(rng.sample(range(len(H)), rng.randint(1, 3)))
        forced = set(rng.sample(range(len(edges)), rng.randint(0, 3)))
        removed = {i for i, path in enumerate(paths) if forced.intersection(path)}
        C = max(bridge_free(n, [e for i, e in enumerate(H)
                               if i not in fixed | removed]), key=len)
        if len(C) <= h:
            continue
        mask = {e for i in fixed for e in paths[i]} | forced
        before = analyze(edges, block, [1 if e in mask else 3 for e in range(len(edges))], h)
        for i in fixed:
            u, v = H[i]
            if u not in C or v not in C or block[u] == block[v]:
                continue
            first = next(e for e in paths[i] if block[edges[e][0]] != block[u]
                         or block[edges[e][1]] != block[u])
            for f in (None, first):
                still = (mask - set(paths[i])) | ({f} if f is not None else set())
                after = analyze(edges, block, [1 if e in still else 3
                                               for e in range(len(edges))], h)
                assert before <= after
                if f is None:
                    assert (first, block[u]) in after - before
                    restored += 1
                elif before == after:
                    failed_hypothesis += 1
                checked += 1
    assert restored > 500 and failed_hypothesis > 500
    return checked, restored, failed_hypothesis


def order_control():
    trials = 0
    for word in combinations_with_replacement(range(5), 10):
        g = word[::-1]
        for d in range(1, len(g)+1):
            changed = [i for i in range(d, len(g)) if g[i] != g[i-d]]
            receipts = {(g[i], i % d) for i in changed}
            assert len(receipts) == len(changed)
            trials += 1
    return trials


if __name__ == "__main__":
    print("graph, restored, forced ties", graph_control())
    print("stride controls", order_control())
